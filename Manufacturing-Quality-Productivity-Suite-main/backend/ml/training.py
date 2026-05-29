"""Machine Learning models for manufacturing quality."""
import pickle
import numpy as np
import pandas as pd
from typing import Tuple, Dict, Any
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.neural_network import MLPRegressor
import logging

logger = logging.getLogger(__name__)


class DefectClassifier:
    """Classifies defect types in manufacturing."""
    
    def __init__(self):
        """Initialize defect classifier."""
        self.model = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = None
        self.classes = None
        
    def train(self, X: pd.DataFrame, y: pd.Series) -> Dict[str, Any]:
        """
        Train defect classifier.
        
        Args:
            X: Feature matrix
            y: Target labels (defect types)
        
        Returns:
            Training metrics
        """
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        self.classes = self.label_encoder.classes_
        
        # Store feature names
        self.feature_names = X.columns.tolist()
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Split and train
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1': f1_score(y_test, y_pred, average='weighted', zero_division=0),
            'samples': len(X_train) + len(X_test)
        }
        
        logger.info(f"Defect Classifier trained: {metrics}")
        return metrics
    
    def predict(self, X: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """
        Predict defect types.
        
        Args:
            X: Feature matrix
        
        Returns:
            Predictions and confidence scores
        """
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        confidences = self.model.predict_proba(X_scaled).max(axis=1)
        
        return self.label_encoder.inverse_transform(predictions), confidences
    
    def save(self, path: str):
        """Save model to disk."""
        with open(f"{path}/defect_model.pkl", 'wb') as f:
            pickle.dump(self.model, f)
        with open(f"{path}/scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        with open(f"{path}/label_encoder.pkl", 'wb') as f:
            pickle.dump(self.label_encoder, f)
        logger.info(f"Defect classifier saved to {path}")
    
    def load(self, path: str):
        """Load model from disk."""
        with open(f"{path}/defect_model.pkl", 'rb') as f:
            self.model = pickle.load(f)
        with open(f"{path}/scaler.pkl", 'rb') as f:
            self.scaler = pickle.load(f)
        with open(f"{path}/label_encoder.pkl", 'rb') as f:
            self.label_encoder = pickle.load(f)
        self.classes = self.label_encoder.classes_
        logger.info(f"Defect classifier loaded from {path}")


class AnomalyDetector:
    """Detects anomalies in equipment sensor data."""
    
    def __init__(self, contamination: float = 0.05):
        """
        Initialize anomaly detector.
        
        Args:
            contamination: Expected proportion of anomalies
        """
        self.model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        self.feature_names = None
        
    def train(self, X: pd.DataFrame) -> Dict[str, Any]:
        """
        Train anomaly detector.
        
        Args:
            X: Feature matrix for normal operation
        
        Returns:
            Training metrics
        """
        self.feature_names = X.columns.tolist()
        X_scaled = self.scaler.fit_transform(X)
        
        self.model.fit(X_scaled)
        
        predictions = self.model.predict(X_scaled)
        n_anomalies = (predictions == -1).sum()
        
        metrics = {
            'samples': len(X),
            'detected_anomalies': int(n_anomalies),
            'anomaly_percentage': float(n_anomalies / len(X) * 100)
        }
        
        logger.info(f"Anomaly Detector trained: {metrics}")
        return metrics
    
    def predict(self, X: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """
        Detect anomalies.
        
        Args:
            X: Feature matrix
        
        Returns:
            Anomaly flags (-1 for anomaly, 1 for normal) and anomaly scores
        """
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        scores = -self.model.score_samples(X_scaled)  # Invert for intuitive scoring
        
        return predictions, scores
    
    def save(self, path: str):
        """Save model to disk."""
        with open(f"{path}/anomaly_model.pkl", 'wb') as f:
            pickle.dump(self.model, f)
        with open(f"{path}/anomaly_scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        logger.info(f"Anomaly detector saved to {path}")
    
    def load(self, path: str):
        """Load model from disk."""
        with open(f"{path}/anomaly_model.pkl", 'rb') as f:
            self.model = pickle.load(f)
        with open(f"{path}/anomaly_scaler.pkl", 'rb') as f:
            self.scaler = pickle.load(f)
        logger.info(f"Anomaly detector loaded from {path}")


class MaintenancePredictor:
    """Predicts maintenance needs based on equipment parameters."""
    
    def __init__(self):
        """Initialize maintenance predictor."""
        self.model = MLPRegressor(
            hidden_layer_sizes=(64, 32),
            activation='relu',
            max_iter=1000,
            random_state=42,
            early_stopping=True,
            validation_fraction=0.1
        )
        self.scaler = StandardScaler()
        self.feature_names = None
        
    def train(self, X: pd.DataFrame, y: pd.Series) -> Dict[str, Any]:
        """
        Train maintenance predictor.
        
        Args:
            X: Feature matrix
            y: Days until maintenance required
        
        Returns:
            Training metrics
        """
        self.feature_names = X.columns.tolist()
        X_scaled = self.scaler.fit_transform(X)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42
        )
        
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        mse = np.mean((y_test - y_pred) ** 2)
        mae = np.mean(np.abs(y_test - y_pred))
        
        metrics = {
            'mse': float(mse),
            'mae': float(mae),
            'rmse': float(np.sqrt(mse)),
            'samples': len(X_train) + len(X_test)
        }
        
        logger.info(f"Maintenance Predictor trained: {metrics}")
        return metrics
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """
        Predict days until maintenance.
        
        Args:
            X: Feature matrix
        
        Returns:
            Predicted days until maintenance
        """
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def save(self, path: str):
        """Save model to disk."""
        with open(f"{path}/maintenance_model.pkl", 'wb') as f:
            pickle.dump(self.model, f)
        with open(f"{path}/maintenance_scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        logger.info(f"Maintenance predictor saved to {path}")
    
    def load(self, path: str):
        """Load model from disk."""
        with open(f"{path}/maintenance_model.pkl", 'rb') as f:
            self.model = pickle.load(f)
        with open(f"{path}/maintenance_scaler.pkl", 'rb') as f:
            self.scaler = pickle.load(f)
        logger.info(f"Maintenance predictor loaded from {path}")
