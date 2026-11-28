"""Data models for safety assessment, rules, and what-if exploration."""
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class RoleEnum(str, Enum):
    SITE_TECHNICIAN = "site_technician"
    SITE_MANAGER = "site_manager"

class TaskEnum(str, Enum):
    BLADE_DELAMINATION_REPAIR = "blade_delamination_repair"
    BLADE_REPLACEMENT = "blade_replacement"
    TOWER_NACELLE_INSPECTION = "tower_nacelle_inspection"
    CRANE_OPERATION = "crane_operation"
    MAJOR_CORRECTIVE_MAINTENANCE = "major_corrective_maintenance"
    SITE_ACCESS_AUTHORIZATION = "site_access_authorization"

class ActionRecommendation(str, Enum):
    GO = "GO"
    NO_GO = "NO_GO"
    DELAY = "DELAY"

class WorkingWindow(BaseModel):
    start_time: datetime
    end_time: datetime
    duration_hours: int

class AssessmentRequest(BaseModel):
    role: RoleEnum = RoleEnum.SITE_TECHNICIAN
    task: TaskEnum = TaskEnum.BLADE_DELAMINATION_REPAIR
    latitude: float = 51.65
    longitude: float = 9.83
    horizon_hours: int = Field(default=24, ge=6, le=72)

class HourlySafetyStatus(BaseModel):
    timestamp: datetime
    hour_offset: int
    is_safe: bool
    violations: List[str]

class AssessmentResponse(BaseModel):
    role: RoleEnum
    task: TaskEnum
    action: ActionRecommendation
    recommended_window: Optional[WorkingWindow] = None
    explanation: str
    timeline: List[HourlySafetyStatus]
    critical_hazards: List[str]
    is_cached_fallback: bool = False

class WhatIfRequest(BaseModel):
    role: RoleEnum
    task: TaskEnum
    latitude: float = 51.65
    longitude: float = 9.83
    shift_hours: int = Field(default=24, description="Shift in hours to evaluate alternative window (e.g. +24 for next day)")

class WhatIfResponse(BaseModel):
    task: TaskEnum
    baseline_action: ActionRecommendation
    alternative_action: ActionRecommendation
    baseline_window: Optional[WorkingWindow]
    alternative_window: Optional[WorkingWindow]
    recommendation_summary: str
    optimal_choice: str
