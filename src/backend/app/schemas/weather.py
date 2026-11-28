"""Data models for weather parameters and forecasts."""
from datetime import datetime
from typing import List
from pydantic import BaseModel, Field

class HourlyForecastRecord(BaseModel):
    timestamp: datetime
    hour_offset: int
    mean_wind_speed_ms: float = Field(..., description="Mean wind speed in meters per second")
    wind_gusts_ms: float = Field(..., description="Maximum wind gusts in meters per second")
    lightning_probability_pct: float = Field(..., description="Lightning strike probability percentage")
    precipitation_mm_h: float = Field(..., description="Precipitation rate in millimeters per hour")
    temperature_c: float = Field(..., description="Air temperature at 2m in degrees Celsius")
    relative_humidity_pct: float = Field(..., description="Relative humidity percentage")

class WeatherForecastResponse(BaseModel):
    location_name: str
    latitude: float
    longitude: float
    generated_at: datetime
    forecast_horizon_hours: int
    hourly_records: List[HourlyForecastRecord]
