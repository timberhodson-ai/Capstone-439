$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot

$key = [System.Net.NetworkCredential]::new('', (Read-Host 'Paste Purdue API key' -AsSecureString)).Password
if ([string]::IsNullOrWhiteSpace($key)) { throw 'Enter your Purdue API key to continue.' }

try {
    $response = Invoke-RestMethod -Uri 'https://genai.rcac.purdue.edu/api/models' -Headers @{
        Authorization = "Bearer $key"
    } -TimeoutSec 30
} catch {
    throw 'Could not list Purdue models. Check your API key and Purdue GenAI Studio access.'
}

$modelIds = @($response.data | ForEach-Object { $_.id } | Where-Object { $_ } | Sort-Object -Unique)
if (-not $modelIds.Count) { throw 'Purdue did not return any model IDs for this key.' }
$modelIds | ForEach-Object { Write-Host $_ }
do {
    $model = (Read-Host 'Paste one model ID from the list').Trim()
} until ($model -cin $modelIds)

$env:GENAI_API_KEY = $key
$env:GENAI_MODEL = $model
if (Get-Command python -ErrorAction SilentlyContinue) {
    python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
} else {
    py -3.14 -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
}
exit $LASTEXITCODE
