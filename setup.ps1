param([switch]$SkipNode)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

if (-not (Test-Path ".env")) { Copy-Item ".env.example" ".env" }
python -m venv .venv
& ".\.venv\Scripts\python.exe" -m pip install --upgrade pip
& ".\.venv\Scripts\python.exe" -m pip install fastapi uvicorn sqlalchemy pydantic python-dotenv httpx agent-framework

if (-not $SkipNode) {
  if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    winget install OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements
  }
}

$env:PATH = "C:\Program Files\nodejs;$env:PATH"
Set-Location frontend
npm install
npm run build
Set-Location $root
Write-Host "Setup complete. Edit .env, then run .\start.ps1."
