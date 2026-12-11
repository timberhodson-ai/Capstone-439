# Video 2 — Technical walkthrough

[Watch Video 2 on YouTube](https://youtu.be/rYn6CBxAS1c)

## 0:00–0:25

Hi! This is Gage Hodson again, using Codex from OpenAI and Purdue's GenAI. This project is for education only and is my work in conjunction with AI. Not just AI's work.

## 0:25–1:30

Project 1 is where I sourced the ADP valuation and the behind-the-scenes DCF that goes into the paper, and Project 2 is where the portfolio, base website, and limits are sourced. Beyond those two projects, the rest is from my work with Codex creating this Monte Carlo simulation of whatever the user wants to know more about and an in-app suggestion system for making improvements.

## 1:30–2:45

[On screen: Shows the ADP price check scenario.]

## 2:45–4:45

[On screen: Shows the locked ADP weight test.]

## 4:45–6:15

[Recording script. Check against the final video.]

Now I'll show how a company scenario can change the ADP price check. I've already generated a scenario here. The app takes historical share-price changes and runs 10,000 simulations with the event assumptions. It shows how often the price rises or falls in those simulations and explains what could drive each outcome.

[On screen: Point to the proposed ADP entry ceiling, then click **Apply scenario ceiling to ADP**.]

When I apply the scenario, the proposed ceiling becomes the active price limit in the valuation section. My hypothetical purchase price stays the same, so I can see whether it passes under the new assumptions. The portfolio weights and historical risk numbers stay the same.

[On screen: Show the active ceiling and price verdict, then click **Reset to original ADP DCF assumptions**.]

Reset brings the ceiling back to $142.60. That lets me compare the scenario with the original valuation without editing the DCF.

## 6:15–7:00

[On screen: Open the 3% ADP test in the validation record. Show the prediction and pre-run GitHub commit link, then scroll to the results table.]

I saved my prediction on GitHub before I ran this test. I kept ADP at $140 and changed only its weight from 5% to 3%. I expected volatility to rise and the worst loss to get worse, and both happened. I expected the estimated return to fall, but it went up slightly, from 12.65% to 12.70%. Both mixes still failed the 7% loss check.
