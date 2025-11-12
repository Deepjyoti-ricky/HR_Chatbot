#!/bin/bash

# Setup script for Ericsson HR Analytics Dashboard

echo "🚀 Setting up Ericsson HR Analytics Dashboard..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check if logo file exists
if [ ! -f "ECON_RGB.png" ]; then
    echo "⚠️  Warning: ECON_RGB.png not found!"
    echo "   Please add the Ericsson logo file to this directory."
    echo "   See LOGO_PLACEHOLDER.md for details."
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "To run the application:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run: streamlit run app.py"
echo ""
echo "⚠️  Remember to configure your Snowflake connection before running!"

