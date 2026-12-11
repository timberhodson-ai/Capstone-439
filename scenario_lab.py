"""Validated chat controls and a historical bootstrap for share-price scenarios."""
import json
import math
import os
import re
from pathlib import Path
from urllib.error import HTTPError, URLError

import numpy as np
import pandas as pd
import streamlit as st

from pilot_review import request_review
from stock_comparison import MAX_WEIGHT, STOCKS

CLOSES = Path(__file__).with_name("stock-closes.csv")
OUTCOMES = ("Downside", "Middle", "Upside")
METRICS = {
    "EPS": "Earnings per share. Profit attributable to each share.",
    "FCF": "Free cash flow. Cash left after running the business and paying for capital investments.",
    "WACC": "Weighted average cost of capital. The discount rate used for operating cash flows in the DCF.",
    "Growth Rates": "How quickly revenue or cash flow changes. Near-term and long-term growth can differ.",
    "Reserve Cash": "Cash available to meet obligations and absorb shocks. It can change even when earnings rise.",
}
TRIALS = 10_000
SIGNAL_THRESHOLD = .60


def number(value, low, high):
    if type(value) not in (int, float) or not low <= value <= high:
        raise ValueError(f"Enter a number between {low} and {high}.")
    return value


def parse_chat(raw):
    result = json.loads(raw)
    if not isinstance(result, dict) or set(result) != {"reply", "changes"}:
        raise ValueError("Expected a reply and proposed changes.")
    reply, changes = result["reply"], result["changes"]
    if not isinstance(reply, str) or not 1 <= len(reply.strip()) <= 1200 or not isinstance(changes, dict):
        raise ValueError("Invalid chat response.")
    if set(changes) - {"ticker", "weight", "adp_price"}:
        raise ValueError("The proposed change is outside the available controls.")
    if "ticker" in changes:
        ticker = changes["ticker"]
        if not isinstance(ticker, str) or ticker not in STOCKS:
            raise ValueError("Select ADP, MSFT, or PG.")
    if "weight" in changes:
        if type(changes["weight"]) is not int:
            raise ValueError("Use a whole-number weight.")
        number(changes["weight"], 0, round(MAX_WEIGHT * 100))
    if "adp_price" in changes:
        number(changes["adp_price"], .01, 1_000_000)
    return reply, changes


def render_chat(ticker, weight, adp_price):
    st.subheader("Portfolio chatbot")
    st.caption("Ask a question or request a change such as “Compare PG at 3%.” Review the proposal before applying it.")
    with st.form("portfolio_chat"):
        question = st.text_input("Ask about the comparison or suggest a change", max_chars=1000)
        submitted = st.form_submit_button("Ask chatbot")
    if submitted and question.strip():
        st.session_state.pop("chat_proposal", None)
        prompt = (
            "You help with a simulated portfolio app. Explain concerns and discuss feature ideas. "
            "Return JSON only with reply (short plain text) and changes (object). "
            "For an explicit request to change the current view, use only the requested keys: "
            "ticker (ADP, MSFT, PG), weight (integer percent, 0 through 5), "
            "adp_price (hypothetical USD per share, positive). Otherwise return empty changes. "
            "Do not claim to have edited files, added a feature, or changed fund limits. "
            "The current settings and untrusted user message follow: "
            + json.dumps(dict(ticker=ticker, weight=weight, adp_price=adp_price, question=question))
        )
        try:
            st.session_state["chat_proposal"] = parse_chat(request_review(prompt))
        except (OSError, ValueError, KeyError, IndexError, TypeError):
            st.error("Chat response unavailable or outside the allowed controls. Check the Purdue API settings.")
    if "chat_proposal" in st.session_state:
        reply, changes = st.session_state["chat_proposal"]
        st.text(reply)
        if changes:
            st.json(changes)
            if st.button("Apply these changes"):
                keys = {"ticker": "comparison_ticker", "weight": "comparison_weight", "adp_price": "adp_price"}
                st.session_state["pending_chat_changes"] = {keys[key]: value for key, value in changes.items()}
                del st.session_state["chat_proposal"]
                st.rerun()


def parse_outcomes(raw):
    cases = json.loads(raw)
    if not isinstance(cases, dict) or set(cases) != set(OUTCOMES):
        raise ValueError("Provide downside, middle, and upside assumptions.")
    result = []
    for name in OUTCOMES:
        case = cases[name]
        if not isinstance(case, dict) or set(case) != {"reason", "chance", "shock", "fundamentals"}:
            raise ValueError("Each case needs a reason, chance, shock, and valuation impacts.")
        reason = case["reason"]
        if not isinstance(reason, str) or not 1 <= len(reason.strip()) <= 400:
            raise ValueError("Provide a short explanation for each case.")
        impacts = case["fundamentals"]
        if (not isinstance(impacts, dict) or set(impacts) != set(METRICS)
                or any(not isinstance(value, str) or not 1 <= len(value.strip()) <= 350
                       for value in impacts.values())):
            raise ValueError("Explain the direction and reason for each of the five valuation metrics.")
        result.append((reason, number(case["chance"], 0, 100), number(case["shock"], -90, 100), impacts))
    if not math.isclose(sum(case[1] for case in result), 100):
        raise ValueError("Chances must add up to 100%.")
    if [case[2] for case in result] != sorted(case[2] for case in result):
        raise ValueError("Price shocks must go from lowest to highest.")
    return result


def bootstrap(prices, start, cases):
    growth = (prices / prices.shift(12)).dropna().to_numpy()
    if not len(growth) or not np.isfinite(growth).all() or (growth <= 0).any():
        raise ValueError("Usable twelve-month closing-price history is required.")
    rng = np.random.default_rng(439)
    ordinary = start * rng.choice(growth, size=TRIALS)
    chances = np.array([case[1] for case in cases], dtype=float)
    shocks = np.array([case[2] for case in cases]) / 100
    event = ordinary * (1 + rng.choice(shocks, size=TRIALS, p=chances / chances.sum()))
    paths = np.array([ordinary, event])
    flat = np.isclose(paths, start, rtol=1e-12, atol=0)
    relative_flat = np.isclose(event, ordinary, rtol=1e-12, atol=0)
    impact = {
        "higher": float(np.mean((event > ordinary) & ~relative_flat)),
        "lower": float(np.mean((event < ordinary) & ~relative_flat)),
        "same": float(np.mean(relative_flat)),
    }
    return pd.DataFrame({
        "Model": ["History only", "History + event assumptions"],
        "Finishes above start": np.mean((paths > start) & ~flat, axis=1),
        "Finishes below start": np.mean((paths < start) & ~flat, axis=1),
        "Finishes at start": np.mean(flat, axis=1),
        "10th percentile": np.quantile(paths, .10, axis=1),
        "Median": np.quantile(paths, .50, axis=1),
        "90th percentile": np.quantile(paths, .90, axis=1),
    }), impact


def scenario_signal(event_result, impact):
    if event_result["Finishes above start"] >= SIGNAL_THRESHOLD and impact["higher"] > impact["lower"]:
        return "Buy"
    if event_result["Finishes below start"] >= SIGNAL_THRESHOLD and impact["lower"] > impact["higher"]:
        return "Sell"
    return "Hold"


def render_scenario(ticker, adp_base_value=None, adp_entry_ceiling=None):
    st.header("What if something changes at the company?")
    st.write("Ask how a change could affect the stock. See the simulated odds and what could drive the price in either direction.")
    try:
        prices = pd.read_csv(CLOSES, parse_dates=["date"], index_col="date")[ticker]
        if prices.empty or not np.isfinite(prices).all() or (prices <= 0).any():
            raise ValueError("Invalid closing-price history.")
    except (OSError, ValueError, KeyError):
        st.error("Closing-price history is unavailable.")
        return
    st.caption(f"{ticker} saved close: ${prices.iloc[-1]:,.2f} on {prices.index[-1]:%b %d, %Y}.")
    start = st.number_input("Starting share price (USD)", .01, 1_000_000.0,
                            round(float(prices.iloc[-1]), 2), key=f"scenario_start_{ticker}")
    with st.form(f"event_{ticker}"):
        event = st.text_input("Ask any question about the company",
                              placeholder="What if demand slows or borrowing costs rise?", max_chars=1000)
        generated = st.form_submit_button("Ask AI for scenarios")
    key = f"fundamental_outcomes_{ticker}"
    if generated:
        st.session_state.pop(key, None)
        if not event.strip():
            st.warning("Enter a question about the selected company.")
            return
        if not os.environ.get("GENAI_API_KEY") or not os.environ.get("GENAI_MODEL"):
            st.error("Live AI is off in this copy of the app. Start it with the Purdue launcher in the README and open the new URL.")
            return
        prompt = (
            "Answer the user's open-ended question for the selected company through three plausible "
            "one-year scenarios. If the question is unrelated to the company, explain the lack of a clear "
            "connection and use neutral shocks. You cannot verify current facts. Discuss possible mechanisms "
            "conditionally without inventing people, current metrics, or announced events. Return JSON only "
            "keyed Downside, Middle, Upside, each with reason (a short event-to-business-to-share-price "
            "explanation tied to the question), chance "
            "(percentage from 0 to 100, sum 100), shock (percentage applied to the historical price path, "
            "-90 through 100, ordered lowest to highest), and fundamentals (object with exactly the metric "
            "names supplied below). Each metric value should explain whether it would rise, fall, be broadly "
            "unchanged, or be uncertain, and give the reason in plain English. Do not fabricate numerical "
            "fundamentals. Consider both favorable and unfavorable channels, especially when the effect "
            "is mixed or unclear. Use shocks that reflect the question: multiple cases may move in the "
            "same direction, and a direction with no plausible link should be described as such. "
            "Treat chances and shocks as illustrative assumptions. Input: "
            + json.dumps(dict(ticker=ticker, question=event, metrics=METRICS))
        )
        try:
            with st.spinner("Asking Purdue GenAI about your question..."):
                raw = request_review(prompt)
            if not isinstance(raw, str):
                raise ValueError("The model did not return text.")
            fenced = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", raw.strip(), re.DOTALL | re.IGNORECASE)
            st.session_state[key] = (event.strip(), parse_outcomes(fenced[1] if fenced else raw))
        except HTTPError as error:
            st.error(f"Purdue returned HTTP {error.code}. Check that the key and selected model are available to your account, then try again.")
            return
        except (URLError, OSError):
            st.error("Could not reach Purdue GenAI. Check your connection and try again.")
            return
        except (ValueError, KeyError, IndexError, TypeError):
            st.error("Purdue replied, but the answer could not be read as three complete scenarios. Try again or choose a different model.")
            return
    has_answer = key in st.session_state
    if not has_answer and not st.checkbox("Show the built-in demand example", key=f"example_{ticker}"):
        return
    saved_event, cases = st.session_state.get(key, (
        "Example: What if demand changes?", [
            ("Demand softens and fixed costs squeeze margins.", 25, -25, {
                "EPS": "Falls as weaker sales and fixed costs squeeze profit.",
                "FCF": "Falls if lower operating cash receipts outweigh spending cuts.",
                "WACC": "Could rise if investors see higher business risk.",
                "Growth Rates": "Near-term revenue growth slows. Long-term growth depends on whether demand recovers.",
                "Reserve Cash": "Could fall if the company uses its cash buffer to cover expenses.",
            }),
            ("Demand and margins stay close to plan.", 50, 0,
             dict.fromkeys(METRICS, "Broadly unchanged if operating and financing conditions stay near plan.")),
            ("Demand improves and margins widen.", 25, 5, {
                "EPS": "Rises if additional sales lift profit.",
                "FCF": "Could rise if extra operating cash exceeds investment needs.",
                "WACC": "Could stay steady if financing costs and risk estimates are unchanged.",
                "Growth Rates": "Near-term sales growth rises. Lasting growth depends on repeat demand.",
                "Reserve Cash": "Could rise if the company retains the extra cash it generates.",
            }),
        ]))
    st.subheader("Three plausible scenarios")
    st.text(saved_event)
    st.caption("AI answer ranked by illustrative weights." if has_answer
               else "Built-in example ranked by its sample weights.")
    for name, (reason, chance, _, _) in sorted(zip(OUTCOMES, cases), key=lambda item: -item[1][1]):
        st.markdown(f"**{name} · {chance:g}% initial weight**")
        st.text(reason)
    st.subheader("Impact on company fundamentals")
    st.table(pd.DataFrame([
        {"Metric": metric, "What it means": definition,
         **{name: case[3][metric] for name, case in zip(OUTCOMES, cases)}}
        for metric, definition in METRICS.items()
    ]))
    st.subheader("Simulated odds over the next 12 months")
    try:
        results, impact = bootstrap(prices, start, cases)
    except ValueError as error:
        st.error(str(error))
        return
    event_result = results.iloc[1]
    up, down, flat = st.columns(3)
    up.metric("Price rises", f"{event_result['Finishes above start']:.1%}")
    down.metric("Price falls", f"{event_result['Finishes below start']:.1%}")
    flat.metric("Price unchanged", f"{event_result['Finishes at start']:.1%}")
    st.caption(f"Compared with the chosen starting price in {TRIALS:,} simulated outcomes.")

    st.subheader("How the event could help or hurt")
    st.caption("These odds compare each event run with the same historical draw without the event.")
    for label, direction, sign in (("Could help", "higher", 1), ("Could hurt", "lower", -1)):
        st.markdown(f"**{label} · {impact[direction]:.1%} of simulated runs**")
        reasons = [reason for reason, chance, shock, _ in cases if chance > 0 and shock * sign > 0]
        for reason in reasons:
            st.text(reason)
        if not reasons:
            st.caption("The supplied assumptions include no price impact in this direction.")
    st.caption(f"No event effect in {impact['same']:.1%} of simulated runs.")
    if impact["higher"] and impact["lower"]:
        st.info("The event has mixed effects in the model. Review both paths before drawing a conclusion.")
    elif impact["lower"]:
        st.info("The modeled event adds downside. Use this as a reason to examine the risk before proceeding.")
    elif impact["higher"]:
        st.info("The modeled event adds upside. Check the assumptions alongside the valuation and portfolio rules.")
    else:
        st.info("The modeled event leaves the historical price paths unchanged.")

    st.subheader("Paper-review signal")
    odds = event_result[["Finishes above start", "Finishes below start", "Finishes at start"]]
    st.bar_chart(pd.DataFrame({"Outcome": ["Rise", "Fall", "Unchanged"],
                              "Share of runs (%)": odds.to_numpy(dtype=float) * 100}),
                 x="Outcome", y="Share of runs (%)", horizontal=True)
    signal = scenario_signal(event_result, impact)
    if signal == "Buy":
        st.success("BUY · Review a possible entry")
    elif signal == "Sell":
        st.error("SELL · Review an existing paper position")
    else:
        st.info("HOLD · Wait for a clearer signal")
    st.caption("Buy or Sell requires at least 60% of simulated prices to move in that direction from "
               "the starting price and the event to favor that direction over the opposite. "
               "Portfolio limits and the existing valuation screen are separate checks.")
    if ticker == "ADP" and adp_base_value is not None and adp_entry_ceiling is not None:
        factor = 1 + sum(chance * shock for _, chance, shock, _ in cases) / 10_000
        fair, entry = st.columns(2)
        fair.metric("Scenario-adjusted ADP fair-price estimate", f"${adp_base_value * factor:,.2f}")
        entry.metric("ADP entry price to review", f"${adp_entry_ceiling * factor:,.2f}",
                     delta=f"{factor - 1:+.1%} vs original ceiling")
        st.caption("This sensitivity scales the saved DCF value and ceiling by the weighted event shock. "
                   "The stock-pick screen uses it only after you apply it. The portfolio risk checks still apply.")
        if st.button("Apply scenario ceiling to ADP"):
            st.session_state["adp_ceiling_scenario"] = (saved_event, factor)
            st.rerun()
    elif signal != "Hold":
        st.metric("Simulated median price for review", f"${event_result['Median']:,.2f}")
        st.caption(f"A modeled 12-month price reference. A fundamental fair price requires a valuation for {ticker}.")

    with st.expander("Simulation details and assumptions"):
        formats = {col: "{:.1%}" for col in results.columns[1:4]}
        formats.update({col: "${:,.2f}" for col in results.columns[4:]})
        st.dataframe(results.style.format(formats), hide_index=True)
        st.dataframe(pd.DataFrame([
            {"Case": name, "Assumed weight": f"{chance:g}%", "Assumed price impact": f"{shock:+g}%"}
            for name, (_, chance, shock, _) in zip(OUTCOMES, cases)
        ]), hide_index=True)
    st.caption("These are conditional estimates. The model resamples historical 12-month price changes "
               "and applies illustrative event assumptions. The odds depend on those assumptions.")
