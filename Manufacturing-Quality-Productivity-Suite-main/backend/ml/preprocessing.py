"""Data preprocessing utilities."""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import logging

logger = logging.getLogger(__name__)


def load_and_preprocess_data(filepath: str) -> pd.DataFrame:
    """
    Load and preprocess manufacturing data.
    
    Args:
        filepath: Path to CSV file
    
    Returns:
        Preprocessed DataFrame
    """
    df = pd.read_csv(filepath)
    
    # Handle missing values
    df = df.fillna(df.mean(numeric_only=True))
    
    # Remove duplicates
    df = df.drop_duplicates()
    
    logger.info(f"Loaded and preprocessed {len(df)} records")
    return df


def create_training_splits(
    df: pd.DataFrame,
    defect_col: str = 'defect_type'
) -> tuple:
    """
    Create feature and target splits for ML models.
    
    Args:
        df: Input DataFrame
        defect_col: Column name for defect labels
    
    Returns:
        Tuples of (features_df, target_series, maintenance_target)
    """
    # Features for defect classification
    defect_features = [
        'temperature_celsius', 'pressure_bar', 'vibration_level',
        'production_speed_percent', 'power_consumption_kwh'
    ]
    
    # Features for anomaly detection
    anomaly_features = [
        'temperature_celsius', 'pressure_bar', 'vibration_level'
    ]
    
    # Features for maintenance
    maintenance_features = [
        'equipment_age_days', 'maintenance_hours_elapsed',
        'last_maintenance_days_ago', 'vibration_level'
    ]
    
    # Create maintenance target (days until maintenance)
    maintenance_target = df['last_maintenance_days_ago'].max() - df['last_maintenance_days_ago']
    
    return (
        df[defect_features],
        df[defect_col],
        df[anomaly_features],
        df[maintenance_features],
        maintenance_target
    )
