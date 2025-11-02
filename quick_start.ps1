# Quick Start Script
# This script sets up and runs your first test

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "UI Automation Testing - Quick Start" -ForegroundColor Yellow
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "`n Creating virtual environment..." -ForegroundColor Green
    python -m venv venv
}

# Activate virtual environment
Write-Host "`n Activating virtual environment..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "`n Installing dependencies..." -ForegroundColor Green
pip install -q -r requirements.txt

# Check if Mock API is running
Write-Host "`n Checking if Mock API is running..." -ForegroundColor Green
try {
    $response = Invoke-WebRequest -Uri "http://localhost:5000" -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
    Write-Host " Mock API is already running!" -ForegroundColor Green
} catch {
    Write-Host " Mock API is not running. Starting it now..." -ForegroundColor Yellow
    Write-Host "`n Please run this command in a separate terminal:" -ForegroundColor Cyan
    Write-Host " python mock_api\app.py" -ForegroundColor White
    Write-Host "`n Waiting 10 seconds for you to start the API..." -ForegroundColor Yellow
    Start-Sleep -Seconds 10
}

# Run a simple test
Write-Host "`n" -NoNewline
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "Running Sample Test..." -ForegroundColor Yellow
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan

pytest tests\test_ui_automation.py::TestUIAutomation::test_01_page_title -v

Write-Host "`n" -NoNewline
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "Test Complete!" -ForegroundColor Green
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan

Write-Host "`n Check the videos folder for the recording!" -ForegroundColor Yellow
Write-Host "`n To run all tests:" -ForegroundColor Cyan
Write-Host " pytest tests\test_ui_automation.py -v --html=test-results\report.html" -ForegroundColor White
Write-Host "`n" -NoNewline
