# Capstone — ADP screening and ETF paper pilot

AI use: OpenAI Codex reused the existing portfolio app and added the ADP eligibility screen and automated checks. The student is responsible for verifying the analysis and approving the committee decision.

This is for education only and does not constitute investment advice.

## Run the app on Windows

1. **Open the project folder.** If you downloaded a ZIP, right-click it and choose **Extract All**. Open the extracted folder. You should see both `app.py` and `requirements.txt`.
2. **Open PowerShell.** Click the address bar at the top of File Explorer. Type `powershell` and press **Enter**. You now have a PowerShell window in the right folder.
3. **Check Python.** Copy just the command below into PowerShell and press **Enter**.

   ```powershell
   python --version
   ```

   You should see Python 3.14 followed by a patch number. If Windows cannot find Python, try `py -3.14 --version`. If that works, replace `python` with `py -3.14` in the next two commands. If neither works, install Python 3.14 and reopen PowerShell from step 2.

4. **Install what the app needs.** Paste this line, press **Enter**, and wait for the PowerShell prompt to come back. You usually only need to do this once.

   ```powershell
   python -m pip install -r requirements.txt
   ```

   If it cannot find `requirements.txt`, go back to step 1 and check the folder.

5. **Start the app.** Paste this line and press **Enter**.

   ```powershell
   python -m streamlit run app.py
   ```

6. **Open the app in your browser.** If it does not open automatically, find **Local URL** in PowerShell. Copy that address, usually `http://localhost:8501`, and paste it into your browser. Keep PowerShell open while you use the app. Press **Ctrl+C** in PowerShell when you are done.

### Shortcut for the original FIN 439 computer

If the temporary Python test setup is still beside your Capstone folder, open PowerShell and paste these two lines. Use the steps above for a downloaded copy on another computer.

```powershell
Set-Location "$env:USERPROFILE\OneDrive\Desktop\FIN 439\Capstone"
& "..\.capstone-test-runtime\python.exe" -m streamlit run app.py
```

The default ADP reference price is $288.90. The app reads the saved October 16 Project 1 DCF to compute the maximum price for admitting ADP to further paper-position risk testing. The existing Project 2 engine runs the ETF paper pilot at 0% live capital. The bundled snapshots support reproducible scenario analysis without data credentials. The ADP reference price is historical, and the ETF optimizer does not estimate ADP's risk contribution.

See [how and when we integrated Projects 1 and 2](docs/integration-history.md) for the original sources, the capstone additions, and the files that show each step.

## Compare a stock with the ETF pilot

In **What changes if we add a stock?**, select ADP, MSFT, or PG and set a direct weight from 0% through 5%. The left side reduces VOO and EEM proportionally to fund the test position. The right side keeps the original 70% VOO and 30% EEM weights. Both use the same saved monthly dates, cost setting, and EEM cap. At 0% the two sides should match. With zero cost, check for a worst 12-month return of −19.73% ending October 2022.

The comparison shows a historical annual return estimate, volatility, and whether each portfolio clears the 7% maximum 12-month loss. ADP also has its own hypothetical purchase-price screen based on the Project 1 DCF. For a quick check, try the saved $288.90 price and then $120. Changing the price changes the ADP screen, while portfolio risk depends on the selected weight and historical returns. [Portfolio rules](docs/decision-memo.md#planned-adp-comparison) · [Data and calculation details](docs/data-card.md#stock-comparison)

The comparison runs with the bundled CSVs. Use **Request portfolio comparison review** for an optional AI explanation of the trade-off. The app rejects responses with digits or missing fields. Read the explanation alongside the calculated results to check its claims.

## AI evidence review

To run live AI, follow [Live Purdue AI setup](#live-purdue-ai-setup).

Use **Request evidence review** to ask the model to prioritize a diligence gap. The app checks the response format and source ID. The analyst compares the proposed check with the evidence and records an acceptance or correction with a reason. ADP can advance to paper-position risk testing only after clearing the valuation screen and completing the review under a viable ETF pilot. If the API fails, use the manual route and preserve the exact prompt, raw model output, and your validation. See [validation and AI use](docs/validation-and-ai-use.md).
## Chat and company scenarios

- **Portfolio chatbot.** Try “Compare PG at 3%.” Read the proposal and click **Apply these changes**. The chatbot can change the selected ticker, weight, and hypothetical ADP price. It can discuss feature ideas. Changes to the app's code still happen in the project files.
- **Company scenarios.** Select a stock, ask an open-ended question such as “What if borrowing costs rise?”, and click **Ask AI for scenarios**. Review the three cases and their possible effects on EPS, free cash flow, WACC, growth rates, and reserve cash. Edit the chances and price shocks, then click **Run 10,000 simulations**.
- **Share prices.** All three stocks use saved closing prices through September 2026. You can enter a different starting price for the simulation. ADP has the separate DCF entry screen.

## Live Purdue AI setup

1. Install the app dependencies using the steps under **Run the app on Windows** above. The portfolio comparison and sample simulation run without a key.
2. In Purdue GenAI Studio, go to **Settings → Account → API Keys** and copy or create your key. [Purdue setup guide](https://docs.rcac.purdue.edu/services/genai/api/)
3. Open PowerShell in the Capstone folder and run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\start-with-purdue.ps1
```

4. At the hidden prompt, paste your API key and press Enter.
5. The launcher lists the model IDs your key can use. Copy one exact ID, paste it at the next prompt, and press Enter.
6. Open the local URL shown in PowerShell, usually `http://127.0.0.1:8502`. Leave PowerShell open while using the app.

The execution policy option applies only to the process running the launcher. The API key is kept in that process and passed to the app.
