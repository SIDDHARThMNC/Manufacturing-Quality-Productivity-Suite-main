"""Anomaly detection for manufacturing equipment."""
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import logging

logger = logging.getLogger(__name__)


def detect_sensor_anomalies(df: pd.DataFrame, contamination: float = 0.05) -> np.ndarray:
    """
    Detect anomalies in sensor readings.
    
    Args:
        df: DataFrame with sensor data
        contamination: Expected proportion of anomalies
    
    Returns:
        Array of anomaly flags
    """
    sensor_features = ['temperature_celsius', 'pressure_bar', 'vibration_level']
    X = df[sensor_features].values
    
    detector = IsolationForest(contamination=contamination, random_state=42)
    anomalies = detector.fit_predict(X)
    
    return anomalies
