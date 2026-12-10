# FIN 439 Capstone conversation

Visible conversation through the request to save this file. Project decisions and data sources also live in README.md and docs/decision-memo.md.

**Where to resume.** The first app version is in this Capstone folder. It compares ADP, MSFT, and PG at up to 5% with the fixed 70% VOO / 30% EEM portfolio and applies a 7% rolling 12-month loss limit. The 5% ADP scenario improved the worst loss from 19.73% to 18.38%, and both portfolios failed the loss check. Clean-copy automated Streamlit tests passed. Next, walk through opening or downloading the app and run it together. The new comparison AI review still needs a live Purdue API check.

## You

Do you recall the github where we gathered the instuctions for the last project? It would have the author for the 439 class as xinde

## Assistant

I’ll check the FIN 439 project references and look for the GitHub repository under Xinde’s name.

## Assistant

I found it. The course GitHub is [CinderZhang/FIN43900-Fall2026](https://github.com/CinderZhang/FIN43900-Fall2026), maintained by Xinde (Cinder) Zhang. Your Project 2 files link back to the [Major Project Student Checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md), and the [course README](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/README.md#projects) links to both Project 2 and the Capstone instructions.

## You

here's the link about our capstone, which I'd like to work on soon, but first can you tell me what I need to have done from the end of project to up until this point in terms of course content

## Assistant

I’ll check the course materials from Project 2 through this week and identify which work is required before the capstone.

## Assistant

Assuming you mean **after Project 2**, the last graded lab was **Lab 20 in Week 13**. After that, the course assigned two self-paced robo-advisor guides and moved into ungraded capstone consultations. You can start the capstone using your Project 1 and Project 2 work. The robo-advisor build is another source you can reuse. [Lab 20](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-13/lab-20-project2-readiness.md) · [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

| When | What you were expected to cover |
|---|---|
| **Week 13, Tuesday** | **Lab 20 and Project 2 readiness.** A partner ran your repo using only the README. You predicted and tested one changed input, documented any fix, and wrote your committee decision. Lab 20 was the final graded checkout, worth 25 points. [Lab 20 instructions](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-13/lab-20-project2-readiness.md) |
| **Week 13, Thursday** | **Robo-advisor, part 1.** Build a Streamlit app that turns a client questionnaire into a stock, bond, and cash allocation, then checks whether historical losses exceeded the client’s tolerance. The guide includes a 60/40 benchmark to verify the numbers. Self-paced and ungraded. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md) |
| **Week 14, Tuesday** | **Robo-advisor, part 2.** Add an AI skill that writes a client letter from the app’s results, and make the app flag any number the letter introduces. Self-paced and ungraded. Thursday was Thanksgiving break. [Week 14 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md) · [Week 14 schedule](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/lessons/week-14/README.md) |
| **Weeks 15–16** | **Capstone development and consultation.** The meetings carry no points, and there’s no scheduled live defense. The final submission and enforced deadline are in Brightspace. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) |

The Week 14 concept carries directly into the capstone. Your app needs a generative AI component that performs a substantive task, a check on its output, and one documented case where you challenged or corrected it. The client-letter exercise shows one way to do that, so you can review the pattern and apply it to your existing projects. [Week 14 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md) · [Capstone requirements](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

I checked the public course materials. Your Lab 20 checkout status, Project 2 submission status, and exact capstone deadline still need verification in Brightspace.

## You

it would be about the end of week 13 and beyond then, right?

## Assistant

Yes. Assuming you finished **Project 2 and Tuesday’s Lab 20**, your catch-up starts **Thursday of Week 13**.

- **End of Week 13:** Self-paced robo-advisor app that turns a client questionnaire into a portfolio and checks historical losses. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)
- **Week 14:** Self-paced AI client-letter exercise that uses the app’s results and flags unsupported numbers. [Week 14 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md)
- **Weeks 15–16:** Capstone work and ungraded consultation sessions. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

The two robo-advisor exercises are ungraded. You can start the capstone with your Project 1 and Project 2 work before completing them.

## You

can what are the deliverables for the robo advisor part 1 we need to catch up on then?

## Assistant

**Part 1 has one deliverable: `robo_app.py`.** It’s a self-paced Week 13 exercise with no graded submission or checkout. [Week 13 Robo-Advisor Guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)

Your Streamlit app should:

- **Collect a client profile.** Ask for age, investment horizon, when they might need the money, whether they have an emergency fund, maximum acceptable 12-month loss, how they would react to a 20% market drop, and their starting investment.
- **Recommend a portfolio.** Write your own rule for allocating among stocks, bonds, and cash. Show the rule and weights, make sure they sum to 100%, and allow a manual override.
- **Backtest the allocation.** Pull stock and cash data from the Ken French Data Library and Treasury yields from FRED. Use monthly data from January 1990 through December 2025 and rebalance monthly. Show CAGR, annualized volatility, max drawdown, the worst rolling 12-month return in percent and dollars, and a growth-of-$1 chart.
- **Check the client’s loss limit.** Flag allocations that exceed it. Hold cash fixed and test stock weights in 10-percentage-point increments to find the highest stock allocation that passes. Report when no mix passes.
- **Include the guide’s attribution footer** for the app design, data sources, and educational use. [Week 13 build instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)

**You’re caught up when** the 60% stocks / 40% bonds / 0% cash test on $100,000 uses **432 months** and gives roughly **8.88% CAGR**, **9.38% volatility**, **−28.40% max drawdown**, and a **−24.41% worst 12-month return** ending in February 2009. The guide also gives three checks for the client loss limit. The AI-written client letter comes in Part 2. [Week 13 verification cases](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md) · [Part 2 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md)

## You

do you have the instructions then, or do you want me to give them to you?

## Assistant

I have the full [Week 13 Part 1 instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md), including the app requirements, data sources, and benchmark tests. No need to resend them. The guide leaves one design choice to you: the rule that turns a client’s answers into stock, bond, and cash weights.

## You

let's work through that then, what do you need from me first info and direction-wise to get started?

## Assistant

The first thing I need from you is **how you want the app to set a client’s starting allocation**. We can use a fictional client. The rest of the build and the benchmark tests are already specified in the guide.

A starting rule would be to use **investment horizon** to set the stock/bond mix, **near-term cash needs and emergency savings** to set the cash share, and **the client’s loss limit and reaction to a 20% drop** to decide whether to reduce stocks. The app would then check the resulting mix against historical losses.

Does that match how you’d want the advisor to work? If you already have a rule in mind, describe it in plain English. You don’t need to pick exact percentages yet.

## You

first, is there any directions given regarding this for a direction I need to go with our scenario?

## Assistant

The guide lets you choose **the client scenario and the allocation rule**. It gives you a required questionnaire and asks you to fill in **“[my rule]”** with your own logic for turning the answers into stock, bond, and cash weights. The app must show that rule, allow a manual override, and check the allocation against the client’s maximum acceptable 12-month loss. [Week 13 build instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md#your-request)

The guide’s **$100,000 at 60% stocks, 40% bonds, and 0% cash** is a benchmark you enter with the manual override to verify the backtest. The **20% and 15% loss limits** are test cases for the loss check. You can choose a fictional client whose time horizon, cash needs, and loss tolerance make your allocation rule easy to explain. [Benchmark and test cases](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md#known-answer)

## You

put this in plain english like I'm a freshamn in highschool with an example of what you need me to say and bullets for each thing

## Assistant

I need two things from you: **a made-up client** and **a simple rule for how the app should split their money**. You can use the example below as-is or change any of the answers.

**1. Tell me about your made-up client**

- **Age.** “They’re 30 years old.”
- **Starting amount.** “They have $10,000 to invest.”
- **Time until they need most of the money.** “They’re investing for 15 years.”
- **Money they might need sooner.** “They might need $1,000 in the next two years.”
- **Emergency savings.** “Yes, they already have money set aside for emergencies.”
- **Biggest loss they can accept in a year.** “They’re okay with losing up to 15%. On $10,000, that’s $1,500.”
- **What they’d do if the market fell 20%.** “They’d get nervous, but they’d leave their investments alone.”

**2. Tell me what you want the app to do with those answers**

- **Stocks.** “If someone has a long time before they need their money, start them with more stocks.”
- **Cash.** “If they’ll need some money soon, keep that amount in cash.”
- **Bonds.** “If they’re uncomfortable with big losses, start them with fewer stocks and more bonds.”
- **Check the result.** “If the mix would have lost more than the client could handle in a past 12-month stretch, show a warning.”

You can reply **“Use that example”** and I can turn those ideas into exact percentages and rules for the app.

## You

I want to imagine this client is like me, so let's say: They're 21, have 20k dollars to invest, and they will need the money in 45 years. Let's also say the money they may need sooner is about 5 thousand in cash, and they have the emergency savings set aside. The biggest loss they can take is 30% because of the early horizon until money is needed, but this is prone to change the closer they are to retirement, and assume if the market fell 20% they would still be quite reassured an dmaybe even positive since that means better investing potential for themselves. bEFORE WE GO OVER WHAT WE WANT THE APP TO DO FOR 2, what is the scope of what we're allowed to do with the app and how can we go just A LITTLE further beyond for potential extra credit?

## Assistant

**Part 1 gives you room to design your own allocation rule.** The course specifies what the app must collect, calculate, and test. You decide how the client’s answers translate into a starting mix of stocks, bonds, and cash. The guide calls Part 1 ungraded and lists no extra-credit option. A small extension could still give you something useful to show if you reuse the app in your capstone. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)

- **What’s required.** Build a Streamlit app that recommends an allocation, lets the client override it, and shows whether the mix would have stayed within their loss limit in the historical test. Keep the course’s 60/40 benchmark available so you can verify the math.
- **What your scenario adds.** Assuming the $5,000 is part of the $20,000, the app can show **$5,000 in cash for nearer-term needs** and **$15,000 for long-term investing**. The emergency fund is separate. That gives you a concrete reason for holding cash even though the client has 45 years until retirement and feels comfortable riding out a market drop.
- **One small step further.** Add a **“Closer to retirement”** comparison. Show the same client today with a 45-year horizon and a 30% loss limit, then let them try a shorter horizon and enter a new loss limit. Put the two allocations and their worst historical 12-month losses side by side. That lets you show how the recommendation changes when the client’s needs change, using the same calculations you already have to build.

I’d keep the comparison as the one add-on. The allocation percentages and the rule that drives them are the next decision.

## You

and just to double check, is this work a part of the final submission for the capstone? Or is it a standalone?

## Assistant

**The Week 13 robo-advisor is a standalone, ungraded exercise.** You don’t have to include `robo_app.py` in your final capstone submission. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)

**You can reuse it in the capstone if it fits your project.** For example, the robo-advisor could handle the investment side, while a corporate-finance analysis supplies an input that affects its recommendation. You’d submit that integrated app and disclose what you reused. You can also build the capstone using your Project 1 and Project 2 work. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## You

can you double check the project to see how they may relate in case I want to keep any concepts from this?

## Assistant

I’ll compare the robo-advisor guide with the capstone brief and your existing capstone files to see which concepts fit.

## Assistant

I checked the capstone brief and your existing files. Your capstone already uses **Project 1’s ADP valuation to decide whether ADP qualifies for further risk testing**, alongside **Project 2’s ETF paper pilot**. The robo-advisor can give you ways to explain and test that decision. The brief explicitly allows reuse of Weeks 13–14 work, and the final app must pass at least one meaningful input between its corporate-finance and investment components. [Your capstone README](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/README.md>) · [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

- **Show what would change the decision.** In the robo-advisor, you might shorten the client’s time horizon and see whether the suggested mix still fits their loss limit. In your capstone, the same side-by-side format could show what happens when ADP’s reference price crosses the valuation cutoff. Show whether ADP advances to further testing and what that means for the ETF paper pilot. [Your capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md>)
- **Make the risk limit easy to read.** The robo-advisor shows the loss limit, the historical result, and whether the result passes. Your capstone could present its own portfolio limits the same way, so the committee can see which limits drive the decision. Your fictional client’s 30% limit belongs to the robo-advisor exercise. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md)
- **Have AI explain results the app can verify.** The Week 14 client-letter exercise flags numbers the app never produced. Your capstone memo already describes an AI review workflow, so this is a concrete check you could apply there. For example, test whether the app flags an AI explanation that cites an ADP cutoff different from the one it calculated. [Week 14 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md) · [Your capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md>)

For the small Part 1 extension, I’d keep the **“closer to retirement” comparison**. It fits your fictional client, and you can reuse the side-by-side format to show the committee exactly what changes when an ADP assumption moves.

## You

can you explain the capstone extremely simply in language like how we did with this work so far and add bullets for the deliverables/ key parts needed?

## Assistant

**Think of the capstone as one app that helps a small investment team make a decision.** You take the company analysis from Project 1 and the portfolio work from Project 2, then connect them so a result from one part affects what the other part does. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

**In your project**, the company is ADP. Your valuation gives the app a price cutoff. The app uses that cutoff to decide whether ADP should move on to more testing. Your portfolio work gives the team an ETF mix to test with pretend money. Your current recommendation is to **try the ETF mix on paper, commit no real money, and leave ADP out of the mix for now**. [Your decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md>)

### What the app and analysis need to do

- **Run from your instructions.** Someone should be able to open your GitHub repo, follow the README, and use the Python web app on their own.
- **Connect the two projects.** Show which number passes between the two parts and what it changes. In your case, the ADP price cutoff changes whether ADP moves on to more investment testing. Say what you reused.
- **Use AI for a meaningful job inside the app.** For example, have it explain what could change the recommendation using the app’s results. Check its output and document one time you challenged or corrected it.
- **Predict what one change will do, then test it.** With AI off, write down what you think will happen if you change one important input. Commit that prediction to GitHub **before** you run the test, then record what happened. The course calls this the **Locked Changed-Input Record**.
- **Test what happens when the two parts hit a problem.** For example, see what the investment side does if it can’t get a usable ADP valuation from the company-analysis side.
- **Make two recommendations.** Say **what the team should do with the investment** and **whether it should approve, revise, defer, or reject the app for making decisions**. Explain what the app can’t tell you and what would change your recommendation. [Capstone requirements](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md#base-requirements)

### What you turn in

- **GitHub repo** with the working app and a README that explains how to start it.
- **Decision memo** (`docs/decision-memo.md`) with your recommendations and reasoning.
- **Validation and AI-use write-up** (`docs/validation-and-ai-use.md`) with your tests, AI checks, and Locked Changed-Input Record.
- **Three YouTube videos** with your face on camera and transcripts enabled. Make them unlisted or public and attach or link the transcripts.
  - **Video 1, up to 6 minutes.** How you built the app with AI.
  - **Video 2, up to 10 minutes.** How the app works.
  - **Video 3, up to 8 minutes.** Your recommendation to the investment team. Start by showing the app running live.
- **Launch-post draft** (`docs/launch-post.md`) of about 800 words explaining the app and the problem it solves. Publishing is optional.
- **Manifest**, a list of links to the required items. Point to the file and function that contain the AI component. Attach the same Markdown files in Brightspace. [Submission instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md#submit)

At the start of your **README, memo, each video, and launch-post draft**, say which AI you used and for what, that you own the analysis and decision, and that the work is for education only. The robo-advisor is optional to reuse. Your ADP and ETF work already gives you a starting point for the capstone. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## You

so is it stated anywhere that we actaually need to do the robo advisor part anywhere? Or is it like an extracurricular activity?

## Assistant

**The robo-advisor is an ungraded course exercise.** The Week 13 and 14 lesson pages ask you to work through it on your own, and both guides explicitly say there’s no lab checkout or grade item. So it’s part of the course material, with no separate submission listed. [Week 13 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-13/README.md) · [Week 14 guide](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/tracks/robo-advisory/week-14/README.md)

**You can complete the capstone without building it.** The brief lists the robo-advisor as one option for reuse. Your Project 1 ADP valuation and Project 2 ETF work can supply the two parts of the capstone. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md#base-requirements)

## You

in that case I'll start on that side of the project, I like some direction from you considering our work so far on how to connect my work, meet the grading standards, and keep the instruction style as we have been doing very simple. Here's the link again, but before you do anything, let me grab the rubric for you that you might not have yet.

## Assistant

Send the rubric when you’re ready. I’ll wait, then use it to show in plain English how your ADP valuation and ETF pilot connect, which grading requirements your work already covers, and what you still need to do.

## You

Criteria	
Decision-ready
Strong
Developing
Minimal
Absent/unusable
Criterion Score
Problem definition and decision usefulness
60 points
Intended user, action, horizon, constraints, Edition A/B boundary, and committee ask are explicit; analysis changes a real decision.

51 points
Decision is clear; one secondary constraint, boundary, or use case needs clarification.

42 points
A recognizable problem exists, but user/action/constraint or A-to-B evidence is materially vague.

24 points
Topic or tool is described without a usable decision; Edition A evidence is absent or nonresponsive.

0 points
No coherent decision problem or evaluable submission.

/ 60
Data integrity and traceability
60 points
Material inputs have source, as-of date, definitions, transformations, exclusions, and reproducible lineage; revisions/licensing/privacy are handled.

51 points
Traceability is substantially complete with one non-load-bearing gap.

42 points
One material input, timing boundary, transformation, or exclusion is weakly supported.

24 points
Data provenance is largely opaque, mixed-time, or silently cleaned; results cannot be trusted.

0 points
Data/evidence is absent, inaccessible, or fabricated/unverifiable.

/ 60
Financial soundness and judgment
80 points
Conventions, units, bridges, benchmarks, constraints, and scenarios are correct; recommendation is a defensible range/action with risks and reversal triggers.

68 points
Finance is sound; one secondary convention, sensitivity, or judgment link needs refinement.

56 points
Core method is recognizable, but a material assumption, convention, or recommendation link is weak.

32 points
Major finance errors or unjustified point precision make the decision unreliable.

0 points
No evaluable financial logic or recommendation.

/ 80
Technical execution and usability
60 points
Clean user can reproduce the visible result; architecture/data flow are coherent; errors, credentials, dependencies, and output are handled safely.

51 points
Runnable and understandable with one noncritical setup/usability defect.

42 points
Material manual repair, undocumented step, brittle dependency, or confusing architecture impedes use.

24 points
Code exists but does not reliably run, expose material output, or demonstrate ownership.

0 points
Repository/code is missing or inaccessible.

/ 60
Validation, sensitivity, and reproducibility
100 points
Known answers, a complete Locked Changed-Input Record with a human-authored AI-off prediction plus predicted and actual decision effect, robustness/failure tests, AI-output checks, and cold-run evidence target the highest-risk claims; limitations drive action.

85 points
Multiple relevant tests pass; one secondary failure mode or reproduction detail is weak.

70 points
Some tests exist, but the locked record, highest-risk claim, benchmark, holdout, sensitivity, or failure condition is inadequately challenged.

40 points
“It runs”/AI agreement/one chart substitutes for validation; reproducibility is largely untested.

0 points
No material validation or reproducibility evidence.

/ 100
Professional communication
40 points
Memo/deck, README, manifest, transcripts, and three distinct videos are accurate, concise, internally consistent, accessible, and fit their audiences.

34 points
Clear and professional with one minor inconsistency or audience-fit defect.

28 points
Understandable, but material duplication, contradiction, organization, or accessibility weakness increases reviewer effort.

16 points
Evidence is confusing, substantially inconsistent, or inaccessible despite partial content.

0 points
Required communication surfaces are absent/unusable.

## Assistant

I’ll compare the rubric with your existing capstone files and turn it into a short list of what to keep, what to test, and what to finish.

## Assistant

**Keep your current capstone.** Your Project 1 valuation sets the price ADP must clear before it can move on to more testing. Your Project 2 portfolio work shows whether the ETF pilot can run within its limits. Put those together into one committee decision: **run the ETF pilot with pretend money, leave ADP out for now, and state what would make you reconsider.** That’s the connection to show in your app, memo, and videos. You can use the robo-advisor’s side-by-side comparison idea without building the robo-advisor. [Capstone README](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/README.md>) · [Decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md>)

### How to meet the rubric

| Rubric item | What to show |
|---|---|
| **Decision usefulness · 60** | Say who’s deciding, how long the pilot runs, what limits it follows, and what you want the committee to approve. Make both calls explicit: **what to do with the portfolio** and **whether the app is ready to guide that decision**. |
| **Data traceability · 60** | For each number that can change the decision, show where it came from, its date, and how you calculated it. Start with the ADP price and valuation cutoff, then do the same for the ETF data. Your files already identify separate saved dates for ADP and the ETFs. |
| **Financial judgment · 80** | Show why ADP stays out and what would make you reconsider. In your saved test, lowering ADP’s price from **$288.90 to $120** cleared the **$142.60** cutoff and triggered an evidence review. That is a concrete change in the decision: ADP became eligible for review, while its portfolio weight stayed at zero. |
| **Technical execution · 60** | Have someone open a fresh copy of the repo, follow the README, and reproduce the result. Save the command they ran, what they saw, and anything they got stuck on. |
| **Validation · 100** | Build on the tests you already have: the missing-valuation test held ADP out while the ETF pilot still ran, and you caught the AI suggesting an exit multiple your DCF doesn’t use. The biggest gap I found is that your saved $120 test has **no verified GitHub commit from before the run**. If you can’t verify that commit, run a fresh test with your own AI-off prediction committed before you run it. Predict both what the app will show and what that means for the committee decision. |
| **Communication · 40** | Use the same numbers and recommendation in the app, memo, and videos. Your local manifest still has placeholders for the three video and transcript links. Finish those and check that course staff can open everything. |

[Validation record](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>) · [Submission manifest](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/manifest.md>)

**Start with the locked test.** It targets the biggest rubric category and gives you a simple before-and-after demo for the committee video. Then do the fresh-copy run and use those verified results to finish the memo and videos. I reviewed the local files. I haven’t verified what’s already on GitHub or run the app in this pass.

One grading detail worth checking: the rubric you pasted mentions **Edition A/B**, while the capstone brief says students keep those editions for their own comparison and submit neither. If the Brightspace assignment gives a capstone-specific instruction, use that to settle what you turn in. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## You

now in one of the emails he sent, he said even meeting the rubric itself can make for a low grade. While I think it is unfair, we should still try to go beyond a little bit to get that better grade without going overboard. Since we still need to make the video time work.

## Assistant

I’d go a little deeper on **one question the committee could actually ask**: “If ADP gets cheap enough, what do we do differently?” That gives you a stronger demo and more evidence for **validation and financial judgment**, which together are worth 180 of the 400 points.

### One small upgrade

Use a **side-by-side comparison** in the app or on one slide:

- **ADP at $288.90.** It fails your $142.60 price cutoff. The recommendation is an ETF-only paper pilot.
- **ADP at a hypothetical $120.** It clears the price cutoff and becomes eligible for an evidence review. Its portfolio weight is still **0%** because it hasn’t cleared the later steps.
- **What the committee learns.** A lower price changes what you investigate next. It takes more evidence to justify putting ADP into the portfolio.

You already have those results. The upgrade is to make the difference easy to see, then use your existing AI correction to show what real review looks like. The AI suggested testing an exit multiple, and you caught that your DCF uses perpetual growth. If you still need a fresh locked test, pick a change you haven’t already seen run and commit your own prediction with AI off before testing it. [Your validation record](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>)

### Keep the videos focused

- **Video 1 — Aim for 4 minutes out of 6.** Explain what AI helped with, what it got wrong, and how you checked it.
- **Video 2 — Aim for 7 minutes out of 10.** Walk through where the ADP cutoff comes from, how the app uses it, and one test that shows what happens when an input is missing.
- **Video 3 — Aim for 5 minutes out of 8.** Open with the app running. Show both prices, explain what changes, and end with your two committee recommendations.

The same example can carry all three videos because each answers a different question: **How did you check the AI? How does the app work? What should the committee do?**

## You

now that we have that in line, lets get going at the very start. What directions do you need and can you give me some examples for how to advance your work on the app when we think we can

## Assistant

**Start with the decision you want the app to help someone make.** Your app already connects the ADP valuation to the ETF paper pilot. The first improvement I’d make is to show that connection clearly on one screen, so you can explain it in under a minute during your video.

### What I need from you first

- **Who will use it?** Example — “A small investment committee deciding whether to try an ETF strategy with pretend money.”
- **What should they decide today?** Example — “Run the ETF paper pilot, commit no real money, and leave ADP out for now.”
- **What should make them reconsider?** Example — “If ADP falls below our valuation cutoff, review the evidence. If it clears that review, test what adding ADP would do to portfolio risk.”
- **How long should the pilot run before they review it?** Example — “Review it after 90 days, or sooner if it breaks a portfolio limit.” The 90 days is an example, so use whatever period you can explain.

### How we can advance the app

1. **Make the first screen answer the committee’s question.** Show the ETF pilot decision, whether ADP clears the price cutoff, and the next action. Someone opening it for the first time should know what you recommend without reading the memo.
2. **Add one before-and-after comparison.** Use your saved example to show what happens when ADP goes from **$288.90 to a hypothetical $120**. It moves from failing the price screen to qualifying for an evidence review. Its weight stays at **0%**. That’s the small upgrade I’d prioritize because it doubles as your committee video demo. [Saved validation results](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>)
3. **Verify the app from a fresh copy.** Check that someone can start it from the README and reproduce the comparison. If you need a fresh locked test for the rubric, use a new scenario and write and commit your own prediction with AI off before anyone runs it.

You can reply **“Use those examples, and review the pilot after ___”** or tell me what you’d change. That gives us enough direction to start with the decision screen.

## You

this is still dealing with ADP though right, so we need to make the direction somewhat close to referencing it in a useful way of tying our work together?

## Assistant

Yes. **ADP is the company you’re deciding whether to add. The ETF paper pilot is the portfolio you’d be adding it to.** That gives your two projects one shared question:

> Should the committee keep the ETF paper pilot as-is, or is ADP cheap enough to justify testing it as a possible addition?

Here’s how I’d make that connection clear in the app:

- **Project 1 answers “Is ADP cheap enough to look at?”** Your ADP valuation sets the **$142.60 price cutoff**. At the saved reference price of **$288.90**, ADP fails the screen.
- **Project 2 answers “What should we run in the meantime?”** Your ETF analysis supports a **70% VOO / 30% EEM** paper pilot with **no real money and no direct ADP exposure**.
- **The capstone answers “What would change our next step?”** At a hypothetical **$120**, ADP passes the price screen and moves to an evidence review. If it clears that review, the next step is to test how adding ADP would affect portfolio risk. The current app stops at deciding whether to advance ADP to that test. [Capstone README](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/README.md>) · [Saved comparison](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>)

I’d put this decision at the top of the app: **“Run the ETF paper pilot. Keep ADP out for now. Revisit ADP if it clears the valuation screen.”** Then show the two ADP prices side by side so the committee can see exactly how your company analysis changes its next action.

## You

I like what you think. Clarifying question, do we know who the app is made for?

## Assistant

Yes. **The app is for an investment committee deciding whether to run the ETF paper pilot and whether ADP deserves further testing.** The capstone brief puts you in the role of lead analyst. You use the app to present your recommendation, and the committee decides whether to act on it. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

I’d put this in your README and memo:

> This app helps an investment committee decide whether to run a simulated ETF portfolio and whether ADP’s price is low enough to justify testing it as a possible addition.

## You

isn't this very similar to the last thing we did though for project 2? How is this any different?

## Assistant

Yes. **The same committee uses the same ETF portfolio work. What changes is the decision the app helps them make.**

- **Project 2:** “Which ETF mix should we try, and does it fit our limits?” Your answer was a **70% VOO / 30% EEM** paper pilot.
- **Capstone:** “Should we keep that ETF pilot as-is, or should we investigate ADP as a possible addition?” Your Project 1 valuation now gives the committee a rule for when to take that next step.

The easiest way to see the difference is to change **one number: ADP’s price**. At **$288.90**, ADP stays out. At a hypothetical **$120**, it clears your **$142.60** cutoff and moves to an evidence review. The ETF mix stays the same in both cases. What changes is **the committee’s next action on ADP**. [Saved comparison](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>)

That’s the connection I’d make visible on the first screen. The capstone also asks the committee to make a second call: **is this app ready to help make that decision?** Your AI review and failure tests give them evidence for that call. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## You

i have an idea, but before we execute, I'd like to get an idea from you for how feasible it is. Could we have an example portfoliothat is what the company has which is stagnant to the right, and then we'll have a portfolio to the left that changesbased off of what stock  we want to test. And this choice would have a dropdown of current metrics/ performance of said stocks. It could be any arbitrary number or amount fo stocks for a list that the user could change, and the app would then show how volatility, expected returns from the year would change (or other metrics too). we would then, have an AI section beneath both that address the changes and possible concerns with adding whatever stock tot he portfolio. But, most notably we will go over ADP in our presentation and have a section addressing what benefit + concern theres is to selecting a stock at a given price estimate. Is that possible/ a good fit for the assignemnt?

## Assistant

**Yes. I’d build it as a “What happens if we add this stock?” screen, with ADP as the main example.** It’s feasible, and it makes the capstone connection stronger. Your Project 1 valuation would tell the committee whether ADP is cheap enough to consider, and your Project 2 portfolio work would show what adding it could do to the portfolio. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

- **Right side — the committee’s starting portfolio.** Keep your **70% VOO / 30% EEM** paper portfolio fixed so there’s always a clear comparison.
- **Left side — the test portfolio.** Pick a stock from a dropdown and choose how much of the portfolio it gets. For example, give ADP a hypothetical **5% weight** and shrink both ETF positions proportionally. That makes the test portfolio **66.5% VOO / 28.5% EEM / 5% ADP**. Start with a short, editable ticker list and test one stock at a time.
- **Show what changed.** Start with **annualized historical return, volatility, and worst 12-month loss** for both portfolios. Use the same dates for both sides. Label the return as historical so the committee knows what the number represents.
- **Give ADP its own price check.** Let the committee enter a hypothetical purchase price and compare it with your **$142.60 valuation cutoff**. At **$120**, ADP clears the price screen, and the committee can weigh that potential benefit against the risk of adding it. The price you type changes the **valuation decision**. The stock weight and its historical returns change the **portfolio risk comparison**. Other tickers can use the portfolio comparison, and each would need its own valuation to get an equivalent price check.
- **Put the AI review underneath.** Have it read both portfolios’ results and point out **one benefit, one concern, and one thing the committee should check next**. Give it the app’s calculated numbers, check what it cites, and save one example where you corrected its reasoning. You already have an AI evidence-review workflow to build on. [Your validation record](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/validation-and-ai-use.md>)

**The smallest version I’d build first is ADP, one weight control, and those three metrics.** Your existing app stops at deciding whether ADP should advance to risk testing. This would add the actual side-by-side test. In the video, you could show the original ETF mix, enter **$120**, test a **5% ADP position**, and explain whether the trade-off is worth taking to the committee. That’s one clear demo with a reason for both projects to be in the same app.

## You

Now, do you think we should discuss constraints on the portfolio, or what's next?

## Assistant

Yes. **Set the portfolio rules first.** The app can show how much risk changes when you add ADP, but the committee needs a rule for deciding whether that change is acceptable.

I’d start with these rules:

- **Keep the starting portfolio fixed.** Use **70% VOO / 30% EEM** as the reference. Both portfolios use pretend money.
- **Test one stock at a time.** Start with ADP at **5%** and take that weight proportionally from the two ETFs. The test mix would be **66.5% VOO / 28.5% EEM / 5% ADP**.
- **Carry over the Project 2 limits that still apply.** Say explicitly which limits apply to the whole portfolio and which apply only to the ETF portion. That matters because adding ADP changes the ETF weights.
- **Pick one clear rule for passing the risk test.** For example, the committee could set a maximum amount by which the test portfolio’s **worst historical 12-month loss** can worsen compared with the starting portfolio. Show historical return and volatility alongside it so the committee can see the trade-off.
- **Use two checks for ADP.** The hypothetical purchase price must clear your valuation cutoff, and the proposed weight must pass the portfolio risk rule. If either check fails, the app should show which one and why.

**The next step is to look at the limits you already used in Project 2** and see which ones answer the ADP question. That gives us a reason for the rules we carry over and helps us decide whether the capstone needs one new limit for adding a single stock.

## You

yes lets do that please gather that information and let me know if you need anything else. Add this information the the necessary files as we work and let me know when you've added them

## Assistant

I’ll pull the portfolio limits from Project 2 and add them to the capstone notes, with any new ADP limits clearly marked for your decision.

## Assistant

I verified the Project 2 rules against the code and memo, then added them to the capstone [decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md:15>) and linked the section from the [README](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/README.md:25>). These are planning updates. The comparison screen still needs to be built.

- **Rules for both portfolios.** Use pretend money, keep weights at 100% with no shorting, hold at least 40% VOO, cap EEM and VB at 30% each, and require an estimated annual return of at least 7% after costs.
- **Rule for the existing ETF stress tests.** Pause the pilot if a stress leaves no portfolio that meets the rules or moves any holding by 15 percentage points or more.
- **How ADP fits in.** Keep the starting portfolio fixed at **70% VOO / 30% EEM**. A hypothetical **5% ADP** position reduces the ETF weights proportionally, giving **66.5% VOO / 28.5% EEM / 5% ADP**. Compare both portfolios over the same dates.

**Two decisions are still open before the app can give ADP a risk pass or fail.**

1. **How large can one stock position be?** Example: “Cap ADP at 5% in the paper test.”
2. **How much worse can the worst 12-month loss get?** Example: “Allow up to 2 percentage points worse than the starting portfolio. If the starting portfolio’s worst loss was 20%, the test portfolio can lose up to 22% and still pass.”

Those are example limits for the capstone. Project 2 set neither one.

## You

also, please add the past used documents+ newly created documents into a folder labeled capstone within our 439 folder

## Assistant

I’ll check what’s already in the FIN 439 Capstone folder and copy in any source documents we used that are still missing.

## Assistant

I added the earlier source documents to [FIN 439 → Capstone → past-labs](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/past-labs>). That includes the Project 1 finance-system README and the Project 2 decision memo, results, validation notes, and Lab 20 readiness report. I verified that all five copies match the originals.

The ADP valuation, updated capstone decision memo, and other capstone documents are in [Capstone → docs](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs>). I’ll save new capstone documents there as we work.

## You

is there any stance we have on the largest stock position in the past?

## Assistant

Project 2 set limits on **ETFs**, with no limit for an individual company stock like ADP.

- **VOO:** At least **40%**. Our starting portfolio held **70%**, and some stress tests moved it to **80%**. VOO is a fund holding many companies.
- **EEM and VB:** Each was capped at **30%**. Those caps applied to those specific funds.
- **ADP:** The current recommendation is **0% direct ADP exposure**. We discussed **5%** as an example to test, and the cap is still open.

So if we choose a **5% maximum for any one company**, that would be a new capstone rule. We could explain it simply: “We’re testing a small addition to the ETF portfolio before considering a larger position.” [Project 2 decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/past-labs/Project 2 decision memo.md>) · [Capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md:15>)

## You

For a stock, given online research, the largest % is 5% and absolutely no higher because this is a stable fund

## Assistant

I’ll record 5% as a hard limit for any individual stock in the proposed paper portfolio.

## Assistant

I added a **hard 5% cap per individual stock** to the [capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md:19>). Exactly 5% is allowed. The comparison screen will reject anything higher. The cap applies to stocks held directly, so the existing ETF limits still apply.

At the cap, the test portfolio would be **66.5% VOO, 28.5% EEM, and 5% ADP**. The memo now records that rule. App enforcement is still pending.

The remaining decision is **how much worse the test portfolio’s worst 12-month loss can be** before it fails your risk check.

## You

While it's hard to set a loss, we want to be a more stable fund and that's the whole point of us choosing ADP in the first place, so the largest loss we would be willing to sustain is based on what I would say is a similar company in this hypothetical situation. So we'll pull this number from that hypothetical competitor, whcih is Schwab's U.S. Dividend Equity ETF at an acceptable loss in a given year of 5.5%. However, this is a company that isn't just a stock fund. While they have obligations as a business to meet, they can still sustain slightly larger losses because that isn't their main measure of performance. Our acceptable loss in a given  year is 7%.

## Assistant

I’ll record 7% as the fund’s loss limit and check how to describe the Schwab comparison accurately.

## Assistant

I added **7% as the maximum acceptable loss over any rolling 12 months** to the [capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md:31>). A loss of exactly 7% passes. A larger loss fails. This is separate from the existing **7% estimated annual return target**.

**The starting portfolio already fails the new check.** Using the saved monthly prices and assuming monthly rebalancing with no trading costs, the **70% VOO / 30% EEM** mix lost **19.73%** in the 12 months ending October 2022. That gives the app a clear job: show whether adding up to 5% ADP improves the result, then say whether either portfolio actually meets the 7% limit. The ADP comparison still needs to be built and tested.

I recorded SCHD as a dividend-equity comparison. I couldn’t verify **5.5%** as a published Schwab loss limit, so the memo treats it as a hypothetical peer assumption. If you have the source for that number, send it and I’ll add the exact period and metric. [Schwab’s SCHD fund page](https://www.schwabassetmanagement.com/products/schd)

## You

it was the case in 2018 as per this link https://www.fool.com/investing/2026/10/11/schwab-s-dividend-etf-s-worst-year-since-2012-was-a-5-5-loss-the-cost-showed-up-in-the-good-years/

## Assistant

I’ll check the article and update the memo to distinguish SCHD’s 2018 result from our 7% loss limit.

## Assistant

I verified the article and added it to the [capstone decision memo](<C:/Users/timbe/OneDrive/Desktop/FIN 439/Capstone/docs/decision-memo.md:31>). SCHD lost about **5.5% including dividends in calendar year 2018**, its worst calendar year from 2012 through 2025. [The Motley Fool](https://www.fool.com/investing/2026/10/11/schwab-s-dividend-etf-s-worst-year-since-2012-was-a-5-5-loss-the-cost-showed-up-in-the-good-years/)

The memo now explains how that result informed **our 7% loss limit**. SCHD’s figure covers January through December 2018. Our app will test every rolling 12-month period in the available data.

## You

what else do we need? are ypu perpared to begin the code for the app, or is there somthing else necessary? Also is ths code like project 2 where someone has to be able to download it and run it easily?

## Assistant

**Yes, we’re ready to start coding.** You’ve already set the two rules we needed: **5% max in any one stock** and **7% max loss over any rolling 12 months**. I don’t need another decision from you to build the first version.

- **The main thing I need to gather is ADP’s historical price data.** Your saved portfolio file has VOO and EEM. I’ll line up ADP with those same months so the two portfolios get a fair comparison.
- **The first version can focus on ADP.** Keep **70% VOO / 30% EEM** fixed on the right. On the left, let the user test **0% to 5% ADP**. Show each portfolio’s estimated annual return, volatility, and worst 12-month loss. Show the ADP price check separately so the committee can see whether it clears valuation *and* whether the test portfolio passes the risk limit.
- **Yes, someone has to be able to download and run it easily, just like Project 2.** The capstone brief asks for a Python web app someone can start from your README without your help. I’d bundle the data so the main comparison runs without credentials, then document how to enable the Purdue AI review and verify the setup from a fresh copy. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

The first check will be simple: **at 0% ADP, both sides should match**, including the starting portfolio’s **19.73% worst 12-month loss** when run on the same saved dates and assumptions. Then we can test whether adding ADP improves the result and whether either mix actually passes.

## You

go ahead and build the first version after we decide on what lists of stocks we should have for the user to be able to check

## Assistant

I’d start with **ADP, Microsoft (MSFT), and Procter & Gamble (PG)**. Three stocks are enough to show how the dropdown works and keep the presentation focused on ADP.

- **ADP** is the main case. It’s the stock we already valued in Project 1, so it gets both the **purchase-price check** and the **portfolio risk comparison**.
- **MSFT** gives the committee a software company to compare with ADP.
- **PG** gives the committee a consumer staples company to compare with ADP.

All three would use the same **5% position cap**, **7% loss limit**, and historical dates. MSFT and PG would show how adding them changes the portfolio. Their purchase-price checks would require their own valuations.

**Does ADP, MSFT, and PG work for the first version?** If you’d rather make the comparison closer to ADP’s business, I’d swap MSFT for **Paychex (PAYX)**.

## You

thats sounds good to me, and they fit our idea of stability too. Go ahead and build the first version, then I'll have you walk me through how to download it. Then we will run it and see what we can improve.

## Assistant

I’ll build the comparison into the existing capstone app, bundle the stock data, and test that the app runs from a fresh copy.

## You

if my computer dies will studio fx have the window close? If so i want to be able to resume our conversation with all the same info from before?

## Assistant

If the computer loses power, the open window and any locally running app will stop. I’ll use the OpenAI docs skill to check how to reopen this conversation, and I’ll keep the build in the Capstone folder so the files are available when you return.

## Assistant

After restarting, reopen the same conversation from your history. I’ve saved the comparison code and data in the Capstone folder. If you have to start a new chat, point it to that folder and the decision memo so it can pick up the project rules. The app test is still in progress.

## You

save our conversation thus far in a file named conversation in capstone folder so i dont lose progress

## Assistant

I’ll save a file named `conversation.md` in the Capstone folder with the project decisions, rubric, and current build status so you can resume from it.
