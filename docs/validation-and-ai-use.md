# Validation and AI use

OpenAI Codex helped integrate the Project 1 ADP DCF and Project 2 ETF dashboard, implement the Purdue GenAI review and output guard, and draft documentation. The two saved evidence dates are October 16, 2026 for the ADP valuation and October 22, 2026 for the ETF analysis. See the [DCF](ADP_project_DCF.md) and [ETF signal data card](data-card.md) for limitations and provenance.

## AI evidence review

`pilot_review.py` holds the exact prompt, API request, and response validation. The guard requires two JSON fields, a known evidence ID, and a bounded text check. An analyst reviews whether the check follows from the cited evidence and records a reason before ADP can advance.

Live Purdue GenAI Studio API run on November 23, 2026, using the configured `gpt-oss:120b` model ID and the exact `PROMPT` in `pilot_review.py`. The app accepted the response structure and the supplied `terminal` evidence ID. The user reported this raw response:

```json
{
  "evidence_id": "terminal",
  "check": "Perform a sensitivity analysis of the terminal growth rate and terminal multiple used in the DCF to quantify how variations affect the estimated enterprise value for ADP."
}
```

**Analyst disposition (student wording, with spelling corrected).** I’d keep the suggestion to check terminal growth because terminal value accounts for 74.6% of ADP’s base-case enterprise value. I’d correct the suggestion to vary a terminal multiple because our DCF uses perpetual growth and has no exit multiple. I’d use our existing WACC and perpetual-growth table to see whether the valuation changes enough to reconsider ADP for the paper pilot. This large percentage of terminal value within the assessment of the company builds too large of a reliance on distant cash flows, so I feel it is necessary to do the latter.

**Follow-up check (Codex-assisted).** The [ADP DCF](ADP_project_DCF.md) reports $243.71 per share in the highest-value cell of its WACC and perpetual-growth grid. Even that value is below the $288.90 reference close before applying any margin-of-safety discount. The saved grid therefore leaves the ETF-only paper-pilot decision intact. The grid reports equity value per share, the measure used for the price screen.

## Cross-component test — missing ADP valuation input

On November 23, 2026, a Streamlit AppTest simulated `FileNotFoundError` when the app tried to read `ADP_project_DCF.json`. The expected result was to hold ADP out and independently evaluate the ETF portfolio using its intact input data. The app displayed the unavailable-valuation error, held ADP out, retained the ETF paper-pilot header, and reported `PASS` for the constrained ETF portfolio. A separate synthetic response with an unknown AI evidence ID was blocked by the guard. These automated checks are separate from the student-authored locked record and the real model interaction.

## Locked Changed-Input Record — AI-OFF Test

The student reports that the professor permitted this scenario to be used for the required record. The student supplied the prediction in chat before Codex ran the test on November 23, 2026. AI assistance was used in discussing the screen and running the test. A pre-run GitHub commit has not been verified.

**Student prediction, verbatim.** “My new estimate for share price is $120 dollars per share and this will include ADP iwth the client test because it now meets the requirement for the upper bound limit of about $142/ share.”

Codex ran the Streamlit app with the default ETF inputs and changed only the hypothetical ADP scenario price. The DCF-based ceiling remained $142.60 per share.

| Result | Before | After |
|---|---|---|
| ADP scenario price | $288.90 per share | $120.00 per share |
| ADP valuation screen | Fails | Clears; evidence review required before advancing |
| Direct ADP paper weight | 0% | 0% |
| ETF decision and constrained mix | Pilot on paper, 70% VOO and 30% EEM | Pilot on paper, 70% VOO and 30% EEM |

The eligibility result matched the prediction. The automated check also confirmed the full ETF comparison was identical before and after. This run recorded the valuation decision only; the evidence review and ADP position-risk test are separate steps.
## Stock comparison verification

On December 8, 2026, a Streamlit AppTest from a clean copy of the app and bundled files opened the default comparison, selected ADP, MSFT, and PG, and verified that a zero stock weight gives identical results on both sides. The starting portfolio's worst 12-month loss was 19.73%; the 5% ADP test lost 18.38%. Both failed the 7% loss check. Separate checks confirmed the 5% cap rejected 5.01% and the $120 scenario cleared the ADP price screen. The manual AI review accepted a qualitative test response and rejected a response containing an unsupported numerical figure. The new comparison review still needs a live Purdue API run and an analyst review of its reasoning. [Saved comparison results](visible-output.md#stock-comparison-results)

## Chat and scenario checks

On December 8, 2026, Streamlit tests used mocked model replies to verify that applying a chat proposal updated the selected ticker, weight, and ADP price. The tests rejected a weight over 5%, an unsupported ticker format, and an attempted change to the loss limit. A mocked CEO-replacement scenario produced the expected three assumption cases and ran the 10,000-trial price simulation. The chatbot and event generator still need a live Purdue API run and an analyst review of the assumptions.

## Locked Changed-Input Record — AI-OFF Test ($140 ADP scenario)

**Student-authored AI-off prediction (verbatim, as supplied).**

> I'm changing the ADP price to $140 dollars away from the initial ~289 dollar amount to test the app. Im keeping the same general vaulation check process based on DCF we had originally done in both Project 1 and 2. I expect the app to show me a success and within the success the portfolio will pass under a heightened expected return even with a slightly raised amount of volatility in the portfolio that is worth the tradeoff. I think this is the case because ADP is a single stock so the volatility will go up and at that price there is very little speculation about how much of what you're paying for is intrinsic vs speculative. This means the committee should be open to purchasing ADP int his circumstance and individual stocks in general so long as they have a low risk profile and appropriate valuation based off of fundamental valuation methods.

**Student-reported result (verbatim).**

> The app shows that ADP clears.

| Check | Starting ETF portfolio | Test portfolio with 5% ADP |
| --- | ---: | ---: |
| Estimated annual return | 12.78% | 12.65% |
| Annualized volatility | 14.99% | 14.81% |
| Worst rolling 12-month return | −19.73% | −18.38% |
| 7% loss check | Fail | Fail |

The student reported the test portfolio figures. The starting figures are from the [saved comparison](visible-output.md#stock-comparison-results). At $140, ADP cleared the valuation screen as predicted. Compared with the starting ETF mix, the 5% ADP portfolio had a slightly lower return estimate and slightly lower volatility. Its worst loss improved by 1.35 percentage points and still exceeded the 7% limit. The hypothetical price changed the valuation verdict. The portfolio comparison reflects the 5% ADP weight and historical returns.

**Committee implication.** Accept the 5% ADP mix for paper testing at the hypothetical $140 price because it improved the worst historical loss by 1.35 percentage points. Treat this as a paper-only exception. The app still reports a failure under the 7% limit, and no live capital is authorized.

The prediction and the initial observation were received together. A GitHub commit containing the prediction before the run has not been verified.

## Locked Changed-Input Record — ADP weight from 5% to 3%

**Student-authored prediction (verbatim).**

> I predict that if we are at a price of $140 dollars for ADP and I shift the weight if it from 5% to 3% that it will actually raise the volatility and lower the returns than if we had it at 5% for the price. I would suggest that it would also raise the loss %in a 12 month period as well.

**Student's predicted committee action (verbatim).**

> At that 3% mix, i think the committee will seek out other ways to diversify than just ETF's similar to this example of ADP as opposed to the just simple way of having etf's. They may also consider bonds as a way to keep their losses lower and bring them down to that 7% limit.

**Before the run:** Keep ADP at the hypothetical $140 price and hold the other app settings fixed. Save the prediction and predicted committee action in a GitHub commit before running the test.

**Student-reported results.** The 3% ADP mix showed a 12.70% estimated annual return after costs, 14.87% annualized volatility, and a −18.92% worst rolling 12-month return. The app displayed changes of −0.08, −0.12, and +0.81 percentage points, respectively, relative to the fixed ETF portfolio.

| Measure | 5% ADP | 3% ADP |
| --- | ---: | ---: |
| Estimated annual return after costs | 12.65% | 12.70% |
| Annualized volatility | 14.81% | 14.87% |
| Worst rolling 12-month return | −18.38% | −18.92% |
| 7% loss check | Fail | Fail |

**Prediction check.** Reducing the ADP weight raised volatility and worsened the worst 12-month loss, as predicted. Estimated annual return rose slightly, contrary to the prediction. The 3% mix still improved the worst historical loss compared with the ETF reference, but the improvement was smaller than at 5%.

**Decision implication.** The smaller position still fails the loss limit, so the test does not support committing live money. It gives the committee a reason to evaluate other mixes, including bonds, in a separate test. No bond allocation was tested here.

**Pre-run GitHub commit:** [56aaca9](https://github.com/timberhodson-ai/Capstone-439/commit/56aaca9326ea63f16814144d394c24f639e8c17b). The student confirmed this commit was made before running the 3% ADP test.

