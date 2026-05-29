"""ML model inference and predictions."""
import pandas as pd
import numpy as np
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class MLPredictor:
    """Wrapper for ML predictions across defects, anomalies, and maintenance."""
    
    def __init__(self, defect_clf, anomaly_detector, maintenance_predictor):
        """
        Initialize predictor with trained models.
        
        Args:
            defect_clf: Trained defect classifier
            anomaly_detector: Trained anomaly detector
            maintenance_predictor: Trained maintenance predictor
        """
        self.defect_clf = defect_clf
        self.anomaly_detector = anomaly_detector
        self.maintenance_predictor = maintenance_predictor
    
    def predict_all(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Make all predictions on input data.
        
        Args:
            data: Input features DataFrame
        
        Returns:
            Dictionary with all predictions
        """
        results = {
            'defect_predictions': None,
            'anomaly_scores': None,
            'maintenance_prediction': None,
            'risk_level': None
        }
        
        try:
            # Select relevant features
            defect_features = [
                'temperature_celsius', 'pressure_bar', 'vibration_level',
                'production_speed_percent', 'power_consumption_kwh'
            ]
            anomaly_features = [
                'temperature_celsius', 'pressure_bar', 'vibration_level',
                'thermal_stress', 'pressure_deviation'
            ]
            maintenance_features = [
                'equipment_age_days', 'maintenance_hours_elapsed',
                'last_maintenance_days_ago', 'vibration_level', 'temperature_celsius'
            ]
            
            # Defect prediction
            if self.defect_clf:
                X_defect = data[defect_features]
                defects, confidences = self.defect_clf.predict(X_defect)
                results['defect_predictions'] = {
                    'types': defects.tolist(),
                    'confidences': confidences.tolist()
                }
            
            # Anomaly detection
            if self.anomaly_detector:
                X_anomaly = data[anomaly_features]
                anomaly_flags, anomaly_scores = self.anomaly_detector.predict(X_anomaly)
                results['anomaly_scores'] = {
                    'flags': anomaly_flags.tolist(),
                    'scores': anomaly_scores.tolist()
                }
            
            # Maintenance prediction
            if self.maintenance_predictor:
                X_maintenance = data[maintenance_features]
                days_to_maintenance = self.maintenance_predictor.predict(X_maintenance)
                results['maintenance_prediction'] = days_to_maintenance.tolist()
            
            # Calculate risk level
            results['risk_level'] = self._calculate_risk_level(results)
            
        except Exception as e:
            logger.error(f"Error in predictions: {str(e)}")
        
        return results
    
    def _calculate_risk_level(self, predictions: Dict) -> List[str]:
        """Calculate overall risk level based on predictions."""
        # Placeholder for risk calculation
        return ['medium'] * 10  # Simplified


class PreprocessingPipeline:
    """Data preprocessing for ML predictions."""
    
    @staticmethod
    def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
        """
        Prepare features for ML models.
        
        Args:
            df: Raw data
        
        Returns:
            Preprocessed features
        """
        df_prep = df.copy()
        
        # Remove outliers
        numeric_cols = df_prep.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            Q1 = df_prep[col].quantile(0.25)
            Q3 = df_prep[col].quantile(0.75)
            IQR = Q3 - Q1
            df_prep = df_prep[
                (df_prep[col] >= Q1 - 1.5*IQR) & (df_prep[col] <= Q3 + 1.5*IQR)
            ]
        
        # Create derived features
        df_prep['thermal_stress'] = (df_prep['temperature_celsius'] - 85) ** 2
        df_prep['pressure_deviation'] = np.abs(df_prep['pressure_bar'] - 100)
        
        return df_prep
    
    @staticmethod
    def select_defect_features(df: pd.DataFrame) -> pd.DataFrame:
        """Select features for defect classification."""
        features = [
            'temperature_celsius', 'pressure_bar', 'vibration_level',
            'production_speed_percent', 'power_consumption_kwh'
        ]
        return df[features]
    
    @staticmethod
    def select_anomaly_features(df: pd.DataFrame) -> pd.DataFrame:
        """Select features for anomaly detection."""
        features = [
            'temperature_celsius', 'pressure_bar', 'vibration_level',
            'thermal_stress', 'pressure_deviation'
        ]
        return df[features]
    
    @staticmethod
    def select_maintenance_features(df: pd.DataFrame) -> pd.DataFrame:
        """Select features for maintenance prediction."""
        features = [
            'equipment_age_days', 'maintenance_hours_elapsed',
            'last_maintenance_days_ago', 'vibration_level', 'temperature_celsius'
        ]
        return df[features]
