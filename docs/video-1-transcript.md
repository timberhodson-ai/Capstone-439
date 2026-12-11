# Video 1 — How I built the app with AI

[Watch Video 1 on YouTube](https://youtu.be/sczRG1yiDIY)

## 0:00–0:25

Hi, my name is Gage Hodson, and this is my capstone project. In this project, I used primarily OpenAI's Codex to construct the app and get feedback on my work. And I used Purdue GenAI Studio as the AI that operates within my app, which we will get into here soon. This work is, again, for education only, and the work is mine with the help of AI and not just AI's. I own the decision and analysis.

## 0:25–1:15

I brought a lot from the past projects. I used the ADP valuation and valuation style for the other stocks, and I used the portfolio assessment and website basis from Project 2's ETF portfolio. Setting the stock cap at 5% again, but with the added 7% loss limit. Codex helped me connect the two projects, but with much development afterwards, as you will see here soon.

## 1:15–2:45

One AI mistake was something the professor and I specifically talked about, which helped a lot in getting it fixed. Both the API keys and the Monte Carlo simulation beyond the base design had issues. The in-app AI capability was not functional until I integrated a way for the user to use their own Purdue GenAI keys when getting the app started. Additionally, the Monte Carlo situation had too much of a probability-related outcome instead of a company's fundamental metric outlook. We fixed this by having the in-app AI keep its simulation capability, but by giving it a set of metrics such as EPS, FCF, WACC, growth rates, and reserve cash. We then shifted it to being able to offer a hold, buy, or sell indicator with a likelihood of whether a scenario is positive or negative for those holding the stock, with where the price may move to.

## 2:45–4:15

I kept in control of the app and my AI by giving precise details on how it was constructed and by taking every section of what the app does step by step. I'll show control of the app and that it functions here by demonstrating that changes from the inputs of the user do change results. The input I will change here is the weight of ADP in the scenario and how that changes the portfolio's overall variance and expected value from the starting portfolio.

I will also change here the ADP scenario price so you can see how the app approaches the paper candidate price ceiling. If I go below 142.60, you can see the Application then accepts the buy option for ADP.

## 4:15–4:35

AI helped me build the app and explore scenarios. I checked its suggestions against my model, chose which assumptions to use, and made the final recommendation myself.
