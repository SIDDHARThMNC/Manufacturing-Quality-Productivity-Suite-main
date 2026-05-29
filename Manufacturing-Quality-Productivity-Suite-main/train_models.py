"""Training script for ML models."""
import pandas as pd
import numpy as np
import pickle
import os
from pathlib import Path
from backend.ml.training import DefectClassifier, AnomalyDetector, MaintenancePredictor
from backend.ml.preprocessing import load_and_preprocess_data, create_training_splits

# Configuration
DATA_PATH = "data/cleaned_retail_sales.csv"
MODEL_PATH = "backend/saved_models"


def train_all_models():
    """Train all ML models."""
    print("=" * 60)
    print("Manufacturing Quality ML Model Training")
    print("=" * 60)
    
    # Create model directory
    Path(MODEL_PATH).mkdir(parents=True, exist_ok=True)
    
    # Load data
    print("\n1. Loading and preprocessing data...")
    df = load_and_preprocess_data(DATA_PATH)
    print(f"   Loaded {len(df)} records from {DATA_PATH}")
    
    # Create training splits
    print("\n2. Creating training splits...")
    defect_features, defect_target, anomaly_features, maintenance_features, maintenance_target = \
        create_training_splits(df)
    print(f"   Defect features shape: {defect_features.shape}")
    print(f"   Anomaly features shape: {anomaly_features.shape}")
    print(f"   Maintenance features shape: {maintenance_features.shape}")
    
    # Train Defect Classifier
    print("\n3. Training Defect Classifier...")
    defect_clf = DefectClassifier()
    defect_metrics = defect_clf.train(defect_features, defect_target)
    print(f"   Accuracy: {defect_metrics['accuracy']:.4f}")
    print(f"   Precision: {defect_metrics['precision']:.4f}")
    print(f"   Recall: {defect_metrics['recall']:.4f}")
    print(f"   F1 Score: {defect_metrics['f1']:.4f}")
    defect_clf.save(MODEL_PATH)
    
    # Train Anomaly Detector
    print("\n4. Training Anomaly Detector...")
    anomaly_detector = AnomalyDetector(contamination=0.05)
    anomaly_metrics = anomaly_detector.train(anomaly_features)
    print(f"   Samples: {anomaly_metrics['samples']}")
    print(f"   Detected anomalies: {anomaly_metrics['detected_anomalies']}")
    print(f"   Anomaly percentage: {anomaly_metrics['anomaly_percentage']:.2f}%")
    anomaly_detector.save(MODEL_PATH)
    
    # Train Maintenance Predictor
    print("\n5. Training Maintenance Predictor...")
    maintenance_predictor = MaintenancePredictor()
    maintenance_metrics = maintenance_predictor.train(maintenance_features, maintenance_target)
    print(f"   RMSE: {maintenance_metrics['rmse']:.2f} days")
    print(f"   MAE: {maintenance_metrics['mae']:.2f} days")
    print(f"   MSE: {maintenance_metrics['mse']:.2f}")
    maintenance_predictor.save(MODEL_PATH)
    
    # Summary
    print("\n" + "=" * 60)
    print("Training Complete!")
    print("=" * 60)
    print(f"\nModels saved to: {MODEL_PATH}")
    print("\nFiles created:")
    for f in os.listdir(MODEL_PATH):
        print(f"  - {f}")
    
    return defect_clf, anomaly_detector, maintenance_predictor


if __name__ == "__main__":
    train_all_models()
