"""Comprehensive unit test suite for backend services."""
import unittest
import asyncio
from datetime import datetime, timedelta
from app.services.weather_client import weather_service
from app.services.safety_evaluator import safety_engine, TASK_THRESHOLDS
from app.schemas.assessment import ActionRecommendation, TaskEnum, RoleEnum
from app.schemas.weather import HourlyForecastRecord
from app.services.llm_explainer import ai_advisor
from fastapi.testclient import TestClient
from app.main import app

class BackendTestSuite(unittest.TestCase):

    def test_weather_service_mock(self):
        forecast = asyncio.run(weather_service.get_forecast(51.65, 9.83, 24))
        self.assertEqual(forecast.location_name, "Hardegsen Wind Farm")
        self.assertEqual(len(forecast.hourly_records), 24)
        for r in forecast.hourly_records:
            self.assertGreater(r.mean_wind_speed_ms, 0)
            self.assertGreaterEqual(r.lightning_probability_pct, 0)

    def test_safety_evaluator_go(self):
        base = datetime.now()
        records = [
            HourlyForecastRecord(
                timestamp=base + timedelta(hours=i),
                hour_offset=i,
                mean_wind_speed_ms=6.0,
                wind_gusts_ms=8.0,
                lightning_probability_pct=0.5,
                precipitation_mm_h=0.0,
                temperature_c=16.0,
                relative_humidity_pct=65.0,
            )
            for i in range(4)
        ]
        action, timeline, windows, hazards = safety_engine.evaluate_task(
            TaskEnum.BLADE_DELAMINATION_REPAIR, records
        )
        self.assertEqual(action, ActionRecommendation.GO)
        self.assertEqual(len(windows), 1)
        self.assertEqual(len(hazards), 0)

    def test_safety_evaluator_no_go(self):
        base = datetime.now()
        records = [
            HourlyForecastRecord(
                timestamp=base + timedelta(hours=i),
                hour_offset=i,
                mean_wind_speed_ms=19.0,
                wind_gusts_ms=25.0,
                lightning_probability_pct=50.0,
                precipitation_mm_h=5.0,
                temperature_c=10.0,
                relative_humidity_pct=99.0,
            )
            for i in range(4)
        ]
        action, timeline, windows, hazards = safety_engine.evaluate_task(
            TaskEnum.BLADE_DELAMINATION_REPAIR, records
        )
        self.assertEqual(action, ActionRecommendation.NO_GO)
        self.assertEqual(len(windows), 0)
        self.assertIn("High Wind Speed", hazards)

    def test_ai_advisor_explanation(self):
        explanation = ai_advisor.generate_explanation(
            RoleEnum.SITE_TECHNICIAN,
            TaskEnum.BLADE_DELAMINATION_REPAIR,
            ActionRecommendation.NO_GO,
            [],
            ["Lightning Threat", "High Wind Speed"],
        )
        self.assertIn("NO-GO", explanation)
        self.assertIn("Lightning Threat", explanation)

    def test_api_health_endpoint(self):
        client = TestClient(app)
        response = client.get("/api/v1/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_api_safety_assess_endpoint(self):
        client = TestClient(app)
        payload = {
            "role": "site_technician",
            "task": "blade_delamination_repair",
            "latitude": 51.65,
            "longitude": 9.83,
            "horizon_hours": 24,
        }
        response = client.post("/api/v1/safety/assess", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("action", data)
        self.assertIn("explanation", data)
        self.assertEqual(len(data["timeline"]), 24)

if __name__ == "__main__":
    unittest.main()
