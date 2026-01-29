# Quick Start Guide for Django Appointment System (PowerShell)

Write-Host "====================================" -ForegroundColor Cyan
Write-Host "Django Appointment System - Quick Start" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
Write-Host "📦 Activating virtual environment..." -ForegroundColor Green
& ".\.venv\Scripts\Activate.ps1"

# Install dependencies if needed
Write-Host "📥 Installing dependencies..." -ForegroundColor Green
pip install -r requirements.txt

# Run migrations
Write-Host "🗄️  Running database migrations..." -ForegroundColor Green
python manage.py migrate

# Create superuser (optional)
Write-Host "👤 Creating superuser (optional)..." -ForegroundColor Green
Write-Host "You can skip this by pressing Ctrl+C" -ForegroundColor Yellow
python manage.py createsuperuser

# Start development server
Write-Host "🚀 Starting development server..." -ForegroundColor Green
python manage.py runserver

Write-Host ""
Write-Host "✅ Server is running!" -ForegroundColor Green
Write-Host "📱 Access the application at: http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host "🔐 Admin panel at: http://127.0.0.1:8000/admin/" -ForegroundColor Cyan
