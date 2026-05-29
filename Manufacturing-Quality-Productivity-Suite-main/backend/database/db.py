"""Database configuration and models."""
import os
from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from backend.config import settings

# Database setup
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class ProductionData(Base):
    """Production and quality metrics."""
    __tablename__ = "production_data"
    
    id = Column(String, primary_key=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    machine_id = Column(String, index=True)
    production_line = Column(Integer)
    product_type = Column(String)
    units_produced = Column(Integer)
    production_speed_percent = Column(Float)
    defect_rate_percent = Column(Float)
    defect_type = Column(String)
    temperature_celsius = Column(Float)
    pressure_bar = Column(Float)
    vibration_level = Column(Float)
    power_consumption_kwh = Column(Float)
    quality_score = Column(Float)


class MaintenanceAlert(Base):
    """Maintenance alerts and predictions."""
    __tablename__ = "maintenance_alerts"
    
    id = Column(String, primary_key=True)
    machine_id = Column(String, index=True)
    alert_type = Column(String)  # predictive, anomaly, threshold
    severity = Column(String)  # low, medium, high, critical
    description = Column(String)
    recommended_action = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    acknowledged = Column(Boolean, default=False)


class DefectClassification(Base):
    """ML predictions for defect classification."""
    __tablename__ = "defect_classifications"
    
    id = Column(String, primary_key=True)
    machine_id = Column(String, index=True)
    predicted_defect_type = Column(String)
    confidence_score = Column(Float)
    actual_defect_type = Column(String)
    was_correct = Column(Boolean)
    created_at = Column(DateTime, default=datetime.utcnow)


# Create tables
Base.metadata.create_all(bind=engine)


def get_db():
    """Get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
