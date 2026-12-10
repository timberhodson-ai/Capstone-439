# How the capstone builds on Projects 1 and 2

AI use. Codex helped integrate and test the earlier code, write the new comparison and scenario features, and draft this record. The analyst owns the financial judgment and committee recommendation. This is an educational paper exercise.

| When | What we used or added | Where to verify it |
| --- | --- | --- |
| October 16, 2026 | **Project 1 evidence.** The ADP discounted cash flow (DCF) supplied the base and downside values per share. | [Project 1 DCF write-up](ADP_project_DCF.md), [saved DCF inputs and results](../ADP_project_DCF.json) |
| October 22, 2026 | **Project 2 evidence.** The original ETF engine supplied the 70% VOO / 30% EEM reference, the 7% estimated annual return hurdle, the ETF weight limits, and the stress rule. | [Project 2 memo](../past-labs/Project%202%20decision%20memo.md), [portfolio code](../portfolio.py), [analysis code](../analysis.py), [data card](data-card.md) |
| By November 23, 2026 | **First capstone integration.** The app turned the Project 1 DCF values into an ADP price ceiling. That ceiling determines whether ADP can advance to evidence review while the Project 2 engine evaluates the ETF paper pilot. We tested a missing DCF file and documented an analyst correction of the AI's DCF suggestion. | [App](../app.py), [validation record](validation-and-ai-use.md) |
| December 8, 2026 | **New stock comparison.** Added historical data for ADP, MSFT, and PG, a side-by-side portfolio test, a 5% direct-stock cap, and a 7% rolling loss limit. The selected weight reduces the original ETF weights proportionally. The ADP DCF remains the source of the separate purchase-price check. | [Comparison code](../stock_comparison.py), [stock data](../stock-prices.csv), [executed results](visible-output.md#stock-comparison-results) |
| December 8, 2026 | **New chatbot and company scenario test.** Added a chatbot that can propose changes to selected controls for analyst approval. Added a share-price simulation that combines saved historical price changes with editable event assumptions. | [Scenario and chat code](../scenario_lab.py), [closing prices](../stock-closes.csv), [scenario data and method](data-card.md#company-scenario-share-prices) |

The integration is easiest to see with ADP. A hypothetical price of $120 clears the Project 1 valuation screen. A separate 5% portfolio test uses the Project 2 reference and shows an 18.38% worst 12-month loss, which fails the new 7% loss check. The committee can distinguish a stock that clears valuation from a portfolio that meets its risk limits.
