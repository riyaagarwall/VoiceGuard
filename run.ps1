
$ErrorActionPreference = "Stop"

Write-Host "`n=== VOICEGUARD SETUP ===" -ForegroundColor Cyan

# Create virtual environment if missing
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

$Python = ".\.venv\Scripts\python.exe"

# Install pinned dependencies
Write-Host "`nInstalling dependencies..."
& $Python -m pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    throw "Dependency installation failed."
}

# Run automated tests
Write-Host "`nRunning automated tests..."
& $Python -m pytest -q

if ($LASTEXITCODE -ne 0) {
    throw "Automated tests failed. Application will not start."
}

# Run sample evaluation
Write-Host "`nRunning sample evaluation..."

& $Python -c "from src.voiceguard.analyzer import analyze_transcript; import json; print(json.dumps(analyze_transcript('You will receive guaranteed returns on this investment.'), indent=2))"

if ($LASTEXITCODE -ne 0) {
    throw "Sample evaluation failed."
}

# Start Flask application
Write-Host "`nStarting VoiceGuard..."
Write-Host "Open http://127.0.0.1:5000 in your browser."

& $Python -m src.voiceguard.app
