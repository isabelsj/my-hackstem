"""Integration tests for FastAPI endpoints."""
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_health_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "wind-farm-safety-backend"}

@pytest.mark.asyncio
async def test_safety_assess_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        payload = {
            "role": "site_technician",
            "task": "blade_delamination_repair",
            "latitude": 51.65,
            "longitude": 9.83,
            "horizon_hours": 24,
        }
        response = await ac.post("/api/v1/safety/assess", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "action" in data
    assert "explanation" in data
    assert len(data["timeline"]) == 24
