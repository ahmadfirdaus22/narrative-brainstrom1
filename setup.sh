#!/bin/bash
# Quick Start Script for Narrative Engine POC
# Run this script to set up your environment quickly

set -e  # Exit on error

echo "🚀 Narrative Engine POC - Quick Setup"
echo "======================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Setup .env file
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY"
    echo "   - ANTHROPIC_API_KEY"
    echo ""
else
    echo "✅ .env file already exists"
    echo ""
fi

# Create results subdirectories
echo "📁 Creating results directories..."
mkdir -p results/pipeline
mkdir -p results/baseline
echo "✅ Results directories created"
echo ""

echo "======================================"
echo "✅ Setup Complete!"
echo "======================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "2. Activate environment: source venv/bin/activate"
echo "3. Run tests:"
echo "   - Test pipeline: python narrative_engine.py"
echo "   - Test baseline: python single_prompt_baseline.py"
echo "   - Full comparison: python run_comparison.py"
echo ""
echo "📖 Read README.md for detailed documentation"
echo ""
