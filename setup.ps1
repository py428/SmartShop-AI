# SmartShop AI - Automated Setup Script for Windows
# Run this script in PowerShell to set up the entire project

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  SmartShop AI - Setup Script" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.10+ from python.org" -ForegroundColor Red
    exit 1
}

# Check Node.js version
Write-Host "Checking Node.js installation..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    Write-Host "✓ Found: Node.js $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js not found. Please install Node.js 18+ from nodejs.org" -ForegroundColor Red
    exit 1
}

# Setup Backend
Write-Host ""
Write-Host "Setting up Python backend..." -ForegroundColor Yellow

# Create virtual environment
if (!(Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Cyan
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment and install dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Cyan
& ".\venv\Scripts\Activate.ps1"
pip install -r requirements.txt
Write-Host "✓ Python dependencies installed" -ForegroundColor Green

# Setup Frontend
Write-Host ""
Write-Host "Setting up React frontend..." -ForegroundColor Yellow
Set-Location frontend

if (Test-Path "node_modules") {
    Write-Host "✓ Node modules already installed" -ForegroundColor Green
} else {
    Write-Host "Installing Node.js dependencies..." -ForegroundColor Cyan
    npm install
    Write-Host "✓ Node.js dependencies installed" -ForegroundColor Green
}

Set-Location ..

# Check for .env file
Write-Host ""
Write-Host "Checking configuration..." -ForegroundColor Yellow
if (!(Test-Path ".env")) {
    Write-Host "⚠ .env file not found!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please create a .env file with your API keys:" -ForegroundColor White
    Write-Host ""
    Write-Host "GROQ_API_KEY='your_groq_api_key'" -ForegroundColor Gray
    Write-Host "ELEVEN_API_KEY='your_elevenlabs_api_key'" -ForegroundColor Gray
    Write-Host "RAPIDAPI_KEY='your_rapidapi_key'" -ForegroundColor Gray
    Write-Host "AMAZON_AFFILIATE_TAG='your-tag-20'" -ForegroundColor Gray
    Write-Host "PRODUCT_NICHE='tech-gadgets'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Get your API keys from:" -ForegroundColor White
    Write-Host "  - GROQ: https://console.groq.com/" -ForegroundColor Cyan
    Write-Host "  - ElevenLabs: https://elevenlabs.io/" -ForegroundColor Cyan
    Write-Host "  - RapidAPI: https://rapidapi.com/ (optional)" -ForegroundColor Cyan
    Write-Host ""
} else {
    Write-Host "✓ .env file found" -ForegroundColor Green
}

# Final instructions
Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the application:" -ForegroundColor White
Write-Host ""
Write-Host "Terminal 1 - Backend:" -ForegroundColor Yellow
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor Gray
Write-Host "  python api.py" -ForegroundColor Gray
Write-Host ""
Write-Host "Terminal 2 - Frontend:" -ForegroundColor Yellow
Write-Host "  cd frontend" -ForegroundColor Gray
Write-Host "  npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "Then open: http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "For detailed documentation, see README.md" -ForegroundColor White
Write-Host ""
