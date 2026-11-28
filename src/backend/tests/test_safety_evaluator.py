"""Unit tests for safety rules engine."""
from datetime import datetime, timedelta
import pytest
from app.schemas.assessment import ActionRecommendation, TaskEnum
from app.schemas.weather import HourlyForecastRecord
from app.services.safety_evaluator import safety_engine

def test_blade_repair_safe_window():
    base = datetime.now()
    records = []
    # 4 hours of completely safe conditions
    for i in range(4):
        records.append(
            HourlyForecastRecord(
                timestamp=base + timedelta(hours=i),
                hour_offset=i,
                mean_wind_speed_ms=7.0,
                wind_gusts_ms=9.0,
                lightning_probability_pct=1.0,
                precipitation_mm_h=0.0,
                temperature_c=15.0,
                relative_humidity_pct=70.0,
            )
        )
    action, timeline, safe_windows, hazards = safety_engine.evaluate_task(
        TaskEnum.BLADE_DELAMINATION_REPAIR, records
    )
    assert action == ActionRecommendation.GO
    assert len(safe_windows) == 1
    assert safe_windows[0].duration_hours == 4
    assert len(hazards) == 0

def test_high_wind_causes_no_go():
    base = datetime.now()
    records = []
    # Severe winds for all hours
    for i in range(4):
        records.append(
            HourlyForecastRecord(
                timestamp=base + timedelta(hours=i),
                hour_offset=i,
                mean_wind_speed_ms=18.0,
                wind_gusts_ms=22.0,
                lightning_probability_pct=0.0,
                precipitation_mm_h=0.0,
                temperature_c=15.0,
                relative_humidity_pct=60.0,
            )
        )
    action, timeline, safe_windows, hazards = safety_engine.evaluate_task(
        TaskEnum.BLADE_DELAMINATION_REPAIR, records
    )
    assert action == ActionRecommendation.NO_GO
    assert len(safe_windows) == 0
    assert "High Wind Speed" in hazards
