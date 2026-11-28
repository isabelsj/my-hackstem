"""FastAPI API routes."""
from typing import List
from fastapi import APIRouter, Query
from app.schemas.assessment import (
    AssessmentRequest,
    AssessmentResponse,
    RoleEnum,
    TaskEnum,
    WhatIfRequest,
    WhatIfResponse,
)
from app.schemas.weather import WeatherForecastResponse
from app.services.llm_explainer import ai_advisor
from app.services.safety_evaluator import TASK_THRESHOLDS, safety_engine
from app.services.weather_client import weather_service

router = APIRouter()

@router.get("/health", tags=["System"])
async def health_check():
    return {"status": "ok", "service": "wind-farm-safety-backend"}

@router.get("/weather/forecast", response_model=WeatherForecastResponse, tags=["Weather"])
async def get_forecast(
    latitude: float = Query(51.65, description="Wind farm latitude"),
    longitude: float = Query(9.83, description="Wind farm longitude"),
    hours: int = Query(24, ge=6, le=72, description="Forecast horizon in hours"),
):
    """Retrieve normalized meteorological forecast data."""
    return await weather_service.get_forecast(latitude, longitude, hours)

@router.get("/safety/tasks", tags=["Safety"])
async def list_supported_tasks():
    """List supported field maintenance activities and operational thresholds."""
    tasks = []
    for task_enum, rules in TASK_THRESHOLDS.items():
        role = (
            RoleEnum.SITE_MANAGER
            if task_enum in (TaskEnum.CRANE_OPERATION, TaskEnum.MAJOR_CORRECTIVE_MAINTENANCE, TaskEnum.SITE_ACCESS_AUTHORIZATION)
            else RoleEnum.SITE_TECHNICIAN
        )
        tasks.append({
            "task_id": task_enum.value,
            "title": task_enum.value.replace("_", " ").title(),
            "role": role.value,
            "min_duration_hours": rules["min_duration_hours"],
            "thresholds": rules,
        })
    return {"tasks": tasks}

@router.post("/safety/assess", response_model=AssessmentResponse, tags=["Safety"])
async def assess_safety(request: AssessmentRequest):
    """Assess whether a task can safely be performed at the selected location and time."""
    forecast = await weather_service.get_forecast(request.latitude, request.longitude, request.horizon_hours)
    action, timeline, safe_windows, hazards = safety_engine.evaluate_task(
        request.task, forecast.hourly_records
    )
    explanation = ai_advisor.generate_explanation(
        request.role, request.task, action, safe_windows, hazards
    )

    return AssessmentResponse(
        role=request.role,
        task=request.task,
        action=action,
        recommended_window=safe_windows[0] if safe_windows else None,
        explanation=explanation,
        timeline=timeline,
        critical_hazards=hazards,
        is_cached_fallback=False,
    )

@router.post("/safety/what-if", response_model=WhatIfResponse, tags=["Safety"])
async def evaluate_what_if(request: WhatIfRequest):
    """Evaluate alternative scheduling windows and compare safety impacts."""
    # Baseline forecast
    forecast = await weather_service.get_forecast(request.latitude, request.longitude, 48)
    
    baseline_records = forecast.hourly_records[:24]
    alternative_records = (
        forecast.hourly_records[request.shift_hours : request.shift_hours + 24]
        if len(forecast.hourly_records) >= request.shift_hours + 24
        else forecast.hourly_records[12:36]
    )

    base_action, _, base_windows, _ = safety_engine.evaluate_task(request.task, baseline_records)
    alt_action, _, alt_windows, _ = safety_engine.evaluate_task(request.task, alternative_records)

    summary, optimal = ai_advisor.compare_what_if(
        request.task, base_action, alt_action,
        base_windows[0] if base_windows else None,
        alt_windows[0] if alt_windows else None,
    )

    return WhatIfResponse(
        task=request.task,
        baseline_action=base_action,
        alternative_action=alt_action,
        baseline_window=base_windows[0] if base_windows else None,
        alternative_window=alt_windows[0] if alt_windows else None,
        recommendation_summary=summary,
        optimal_choice=optimal,
    )
