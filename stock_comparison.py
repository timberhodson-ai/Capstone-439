"""Compare a direct stock position with the frozen ETF paper portfolio."""
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import EEM_MAX, OBJECTIVE, PRICES, VOO_MIN

STOCKS = {"ADP": "Automatic Data Processing", "MSFT": "Microsoft", "PG": "Procter & Gamble"}
MAX_WEIGHT = .05
LOSS_LIMIT = .07
STOCK_PRICES = Path(__file__).with_name("stock-prices.csv")


def compare(ticker, weight, cost_bps=0, eem_max=EEM_MAX):
    if ticker not in STOCKS or not 0 <= weight <= MAX_WEIGHT:
        raise ValueError("Select a listed stock and a weight from zero through five percent.")
    etfs = pd.read_csv(PRICES, parse_dates=["date"]).set_index("date")[["VOO", "EEM"]]
    stocks = pd.read_csv(STOCK_PRICES, parse_dates=["date"]).set_index("date")
    if not etfs.index.equals(stocks.index):
        raise ValueError("Stock prices must cover the same month-ends as the ETF snapshot.")
    prices = etfs.assign(**{ticker: stocks[ticker]})
    if not np.isfinite(prices.to_numpy()).all() or (prices <= 0).any().any():
        raise ValueError("Every comparison price must be positive and finite.")
    returns = prices.pct_change(fill_method=None).iloc[1:]
    base = {"VOO": .70, "EEM": .30, ticker: 0.0}
    test = {"VOO": .70 * (1 - weight), "EEM": .30 * (1 - weight), ticker: weight}
    return (summarize(returns, test, cost_bps, eem_max),
            summarize(returns, base, cost_bps, eem_max),
            summarize(returns, {ticker: 1.0}, 0, eem_max),
            returns.index[0].date(), returns.index[-1].date())


def summarize(returns, weights, cost_bps, eem_max):
    monthly = returns[list(weights)].dot(pd.Series(weights))
    monthly -= cost_bps / 10_000 / 12
    rolling = (1 + monthly).rolling(12).apply(np.prod, raw=True) - 1
    worst_end = rolling.idxmin()
    annual_return = float(monthly.mean() * 12)
    worst_loss = float(rolling.loc[worst_end])
    voo_weight = weights.get("VOO", 0)
    eem_weight = weights.get("EEM", 0)
    mandate_reasons = [
        reason for failed, reason in (
            (annual_return < OBJECTIVE - 1e-12,
             f"Estimated annual return after costs is {annual_return:.2%}. The minimum is {OBJECTIVE:.0%}."),
            (voo_weight < VOO_MIN - 1e-12,
             f"VOO weight is {voo_weight:.1%}. The minimum is {VOO_MIN:.0%}."),
            (eem_weight > eem_max + 1e-12,
             f"EEM weight is {eem_weight:.1%}. The selected maximum is {eem_max:.0%}."),
        ) if failed
    ]
    return {
        "weights": weights,
        "annual_return": annual_return,
        "volatility": float(monthly.std(ddof=1) * np.sqrt(12)),
        "worst_return": worst_loss,
        "worst_end": worst_end.date().isoformat(),
        "loss_pass": worst_loss >= -LOSS_LIMIT - 1e-12,
        "mandate_pass": not mandate_reasons,
        "mandate_reasons": mandate_reasons,
    }
