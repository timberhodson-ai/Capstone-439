# Data card — lagged VOO monthly momentum

The bundled `prices.csv` contains 61 aligned month-end adjusted closes for VOO, QQQ, VB and EEM from September 2021 through September 2026. Each row represents the last trading day's close, labeled with its calendar month-end. Lab 15 saved the Yahoo Finance extracts on October 22, 2026. [Source metadata and hashes](../source-estimates.json)

`signal()` sets the availability boundary at October 22, 2026, the saved extract date. It excludes the September month-end from the **signal** under the one-full-calendar-month lag convention, so the newest eligible signal month is August. It divides the August VOO adjusted close by July's and subtracts one. The portfolio estimation window uses the September close, which was already in the extract when this snapshot was assembled.

The signal is available for the documented October 22 decision and is displayed as a timing diagnostic. It has no weight-setting role. The snapshot contains adjusted closes as downloaded on October 22. Earlier historical decision dates would require archived vintages to verify what was actually available then. The package makes no historical trading or performance claim from the signal.

## Stock comparison

`stock-prices.csv` holds 61 monthly adjusted closes for ADP, MSFT, and PG, downloaded December 8, 2026. Data are from Yahoo Finance's chart endpoint, using monthly observations from September 2021 through September 2026. Each timestamp was mapped to the calendar month-end in the ETF snapshot. Prices use the adjusted-close field, which reflects distributions and splits. The preparation required an exact month match for every ticker and kept no observations after September 2026. No missing prices were filled. This is a retrospective comparison using a later data vintage for the stocks. [ADP](https://query2.finance.yahoo.com/v8/finance/chart/ADP?period1=1630454400&period2=1790812800&interval=1mo) · [MSFT](https://query2.finance.yahoo.com/v8/finance/chart/MSFT?period1=1630454400&period2=1790812800&interval=1mo) · [PG](https://query2.finance.yahoo.com/v8/finance/chart/PG?period1=1630454400&period2=1790812800&interval=1mo)

Monthly portfolio returns are weighted sums of monthly adjusted-close returns, with rebalancing to the displayed weights each month. The annual cost assumption is subtracted in twelve equal monthly portions. The annual return estimate is twelve times the average monthly net return. Volatility is the sample standard deviation of monthly returns multiplied by the square root of twelve. Worst rolling 12-month return is the minimum compounded net return over all consecutive 12-month windows.
## Company scenario share prices

`stock-closes.csv` uses monthly closing prices from the same Yahoo Finance extracts as the stock comparison. This price series excludes cash dividends. The simulation draws 10,000 historical 12-month price changes with replacement and applies one independently sampled event shock to each draw. A fixed seed makes the results repeatable. The reference and event cases share the same historical draws. Historical windows overlap, and the scenario chances and shocks are assumptions.

The company scenario tool accepts open-ended questions about the selected stock. It ranks three plausible cases by their initial illustrative weights and explains possible effects on EPS, FCF, WACC, growth rates, and reserve cash for each case. These explanations are qualitative. The share-price simulation uses the editable event shocks and does not recalculate the DCF from these explanations.

