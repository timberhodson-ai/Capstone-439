# Start the Capstone app with Purdue AI

1. Install the app dependencies using the main README.
2. In Purdue GenAI Studio, go to **Settings → Account → API Keys** and copy or create your key. [Purdue setup guide](https://docs.rcac.purdue.edu/services/genai/api/)
3. Open PowerShell in the Capstone folder and run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\start-with-purdue.ps1
```

4. At the hidden prompt, paste your API key and press Enter.
5. The launcher lists the model IDs your key can use. Copy one exact ID, paste it at the next prompt, and press Enter.
6. Open the local URL shown in PowerShell, usually `http://127.0.0.1:8502`. Leave PowerShell open while using the app.

The execution policy option applies only to the process running the launcher. The API key is kept in that process and passed to the app.
