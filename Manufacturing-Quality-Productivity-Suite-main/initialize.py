"""Initialize manufacturing dataset and models."""
import sys
import os
from pathlib import Path

def initialize_project():
    """Initialize project with data and models."""
    print("=" * 60)
    print("Manufacturing Quality Suite - Project Initialization")
    print("=" * 60)
    
    # Step 1: Generate dataset
    print("\n1. Generating 5000-row manufacturing dataset...")
    try:
        from data.generate_data import generate_manufacturing_dataset, save_dataset, create_cleaned_version
        df = generate_manufacturing_dataset(n_rows=5000)
        save_dataset(df, "data/sample_retail_sales.csv")
        create_cleaned_version(df, "data/cleaned_retail_sales.csv")
        print("   ✓ Dataset generated successfully")
    except Exception as e:
        print(f"   ✗ Error generating dataset: {str(e)}")
        return False
    
    # Step 2: Create model directory
    print("\n2. Creating model directory...")
    model_dir = Path("backend/saved_models")
    model_dir.mkdir(parents=True, exist_ok=True)
    print("   ✓ Model directory created")
    
    # Step 3: Train models
    print("\n3. Training ML models...")
    try:
        from train_models import train_all_models
        train_all_models()
        print("   ✓ Models trained successfully")
    except Exception as e:
        print(f"   ✗ Error training models: {str(e)}")
        return False
    
    # Step 4: Create logs directory
    print("\n4. Creating logs directory...")
    log_dir = Path("logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    (log_dir / "app.log").touch()
    print("   ✓ Logs directory created")
    
    # Step 5: Verify structure
    print("\n5. Verifying project structure...")
    required_dirs = [
        "backend/agents",
        "backend/database", 
        "backend/ml",
        "backend/rag",
        "backend/routes",
        "backend/services",
        "backend/tests",
        "backend/saved_models",
        "data/documents",
        "logs"
    ]
    
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"   ✓ {dir_path}")
        else:
            print(f"   ✗ {dir_path} NOT FOUND")
    
    # Summary
    print("\n" + "=" * 60)
    print("Initialization Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Configure .env file with Azure credentials")
    print("2. Run: pytest backend/tests/ -v")
    print("3. Start app: python -m uvicorn backend.main:app --reload")
    print("4. Visit: http://localhost:8000/docs")
    print("\nFor Docker:")
    print("1. docker-compose up -d")
    print("2. Visit: http://localhost:8000/docs")
    
    return True


if __name__ == "__main__":
    success = initialize_project()
    sys.exit(0 if success else 1)
