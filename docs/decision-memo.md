# Decision memo — ADP screening and ETF paper pilot

AI use: OpenAI Codex helped reuse the portfolio app, build and test the ADP screen and AI review workflow, and draft this memo. The analyst owns the final analysis and decision after review.

This is for education only and does not constitute investment advice.

**Investment action.** Accept the 5% ADP mix for paper testing at the hypothetical $140 entry price, with 0% live capital. Keep 70% VOO / 30% EEM as the reference. ADP clears the valuation screen and the test mix reduces the worst historical loss from 19.73% to 18.38%. This is a paper-only exception based on that improvement. Both portfolios still fail the 7% loss check. [Test record](validation-and-ai-use.md)

**System decision.** Approve the app for paper analysis and further testing. Defer using it to authorize an allocation until the proposed portfolio meets the loss limit, another analyst reproduces the workflow, and out-of-sample tests with realistic trading costs support the decision. Revisit system approval if results cannot be reproduced, sources cannot be verified, or an unresolved AI review issue affects the decision.

The October 16 ADP DCF has a $178.24 base value and $157.12 downside value. The $288.90 historical reference price exceeds the $142.60 screen ceiling, calculated as the lower of 80% of base value and downside value. Reconsider diligence if a verified price and updated DCF satisfy that screen. Before assigning any ADP paper weight, complete the evidence review and estimate ADP's incremental portfolio risk, including overlap with the ETFs.

The original Project 2 ETF stresses moved a holding by at most 10 percentage points, below the 15-point stop threshold. The existing stress rule also calls for a stop if a scenario leaves no feasible mix. The new comparison estimates ADP's effect using a historical sample. Future losses, realized costs, and the effect of different estimation windows remain uncertain.

## Planned ADP comparison

Keep the Project 2 paper portfolio fixed at 70% VOO and 30% EEM. Test one hypothetical ADP weight at a time, funded by reducing both ETF weights proportionally.

**Single-stock limit.** The comparison caps any individual stock held directly at 5% of the total paper portfolio to limit reliance on one company. At the cap, the test portfolio is 66.5% VOO, 28.5% EEM, and 5% ADP. The existing ETF rules still apply.

| Project 2 rule | How it applies to the comparison |
| --- | --- |
| Fully invested, long-only, 0% live capital | Apply to both portfolios. Weights total 100% and every holding has a nonnegative weight. |
| At least 40% VOO, at most 30% EEM, and at most 30% VB | Apply to the entire portfolio, including ADP. VB is 0% in the proposed comparison. |
| At least 7% estimated annual return after costs | Apply to both portfolios using the same estimation dates and cost assumptions. The estimate comes from historical data. |
| Minimize estimated annual volatility on a five-point grid | This is how Project 2 found the reference mix. The comparison measures the effect of a chosen ADP weight against that fixed mix. |
| Stop if an ETF stress makes the mandate infeasible or moves any holding by at least 15 percentage points | This rule applies to the original ETF stress tests. The separate 7% loss limit applies to both portfolios in the stock comparison. |

Compare annual return estimates, annualized volatility, and worst rolling 12-month losses over the same completed months. Use the DCF's $142.60 price ceiling and the existing evidence review to decide whether ADP should advance. The hypothetical price changes the valuation verdict. The selected weight and historical returns determine the portfolio metrics.

**12-month loss limit.** Flag either portfolio if its worst historical rolling 12-month return falls below −7%. A loss of exactly 7% passes this check. If both portfolios exceed the limit, show that neither passes, even if adding ADP improves the result. The 7% limit is the hypothetical committee's risk tolerance, reflecting its preference for stability and its assumption that the business can absorb some investment losses. Use the [Schwab U.S. Dividend Equity ETF](https://www.schwabassetmanagement.com/products/schd) as a dividend-equity comparison. The Motley Fool reported that SCHD lost about 5.5% including dividends in calendar year 2018, its worst calendar year from 2012 through 2025. That historical result informed the choice of 7%. The risk test checks all rolling 12-month windows in the available sample. [The Motley Fool, October 11, 2026](https://www.fool.com/investing/2026/10/11/schwab-s-dividend-etf-s-worst-year-since-2012-was-a-5-5-loss-the-cost-showed-up-in-the-good-years/) The 7% loss limit and the 7% estimated-return hurdle are separate checks.

**Reference check.** Using the saved monthly prices, monthly rebalancing, and zero costs, the 70% VOO / 30% EEM portfolio lost 19.73% over the 12 months ending October 31, 2022. It fails the 7% loss check and remains the reference for evaluating the paper-only exception.
