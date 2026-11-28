"""Application configuration settings."""
import os
from pydantic import BaseModel

class Settings(BaseModel):
    APP_NAME: str = "HackSTEM Wind-Farm AI Safety Assistant"
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = True
    SIEMENS_WEATHER_API_KEY: str = os.getenv("SIEMENS_WEATHER_API_KEY", "")
    SIEMENS_WEATHER_API_URL: str = os.getenv("SIEMENS_WEATHER_API_URL", "https://api.siemens-energy.com/weather/v1")
    USE_MOCK_WEATHER: bool = os.getenv("USE_MOCK_WEATHER", "true").lower() in ("true", "1", "yes")
    DEFAULT_LATITUDE: float = 51.65  # Hardegsen, Germany
    DEFAULT_LONGITUDE: float = 9.83

settings = Settings()
