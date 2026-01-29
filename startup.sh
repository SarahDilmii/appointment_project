#!/bin/bash
# Quick Start Guide for Django Appointment System

echo "===================================="
echo "Django Appointment System - Quick Start"
echo "===================================="

# Activate virtual environment
echo "📦 Activating virtual environment..."
.venv\Scripts\activate

# Install dependencies if needed
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py migrate

# Create superuser (optional)
echo "👤 Creating superuser (optional)..."
echo "You can skip this by pressing Ctrl+C"
python manage.py createsuperuser

# Start development server
echo "🚀 Starting development server..."
python manage.py runserver

echo ""
echo "✅ Server is running!"
echo "📱 Access the application at: http://127.0.0.1:8000/"
echo "🔐 Admin panel at: http://127.0.0.1:8000/admin/"
