#!/bin/bash

# Manufacturing Quality & Productivity Suite - Startup Script

set -e

echo "=========================================="
echo "Manufacturing Quality & Productivity Suite"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python --version

# Create virtual environment if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Generate dataset if needed
if [ ! -f "data/sample_retail_sales.csv" ]; then
    echo "Generating 5000-row manufacturing dataset..."
    python -c "from data.generate_data import generate_manufacturing_dataset, save_dataset, create_cleaned_version; \
               df = generate_manufacturing_dataset(5000); \
               save_dataset(df); \
               create_cleaned_version(df)"
fi

# Run tests
echo ""
echo "Running tests..."
pytest backend/tests/ -v --tb=short

# Start application
echo ""
echo "Starting Manufacturing Quality & Productivity Suite..."
echo "API Documentation: http://localhost:8000/docs"
echo ""

python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
