"""Unit tests for weather service and data models."""
import pytest
from app.services.weather_client import weather_service

@pytest.mark.asyncio
async def test_get_mock_forecast():
    forecast = await weather_service.get_forecast(51.65, 9.83, hours=24)
    assert forecast.location_name == "Hardegsen Wind Farm"
    assert len(forecast.hourly_records) == 24
    
    first_hour = forecast.hourly_records[0]
    assert first_hour.mean_wind_speed_ms > 0
    assert first_hour.lightning_probability_pct >= 0
    assert 0 <= first_hour.relative_humidity_pct <= 100
