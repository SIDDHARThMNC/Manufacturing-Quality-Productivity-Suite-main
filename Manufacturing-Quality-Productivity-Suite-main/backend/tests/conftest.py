"""pytest configuration."""
import pytest
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


@pytest.fixture
def sample_production_data():
    """Sample production data for testing."""
    return {
        'machine_id': 'M001',
        'timestamp': '2024-01-01T12:00:00',
        'temperature_celsius': 85.5,
        'pressure_bar': 100.2,
        'vibration_level': 2.5,
        'production_speed_percent': 95.0,
        'defect_rate_percent': 2.5,
        'defect_type': 'Surface_Scratch',
        'power_consumption_kwh': 45.0,
        'equipment_age_days': 365,
        'last_maintenance_days_ago': 30,
        'quality_score': 97.5
    }


@pytest.fixture
def sample_batch_data():
    """Sample batch of production records."""
    return [
        {
            'machine_id': f'M{i:03d}',
            'temperature_celsius': 85.0 + i % 5,
            'pressure_bar': 100.0 + i % 3,
            'vibration_level': 2.0 + (i % 10) * 0.1,
            'production_speed_percent': 90 + (i % 20),
            'defect_rate_percent': (i % 50) / 10,
            'quality_score': 100 - ((i % 50) / 10)
        }
        for i in range(100)
    ]
