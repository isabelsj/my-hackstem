"""Safety Rules and Continuous Working Window Evaluation Engine."""
from typing import Dict, List, Tuple
from app.schemas.assessment import (
    ActionRecommendation,
    HourlySafetyStatus,
    RoleEnum,
    TaskEnum,
    WorkingWindow,
)
from app.schemas.weather import HourlyForecastRecord

# Threshold specifications per task based on Siemens Energy operational standards
TASK_THRESHOLDS: Dict[TaskEnum, dict] = {
    TaskEnum.BLADE_DELAMINATION_REPAIR: {
        "min_duration_hours": 3,
        "max_mean_wind_speed_ms": 10.0,
        "max_wind_gusts_ms": 12.0,
        "max_lightning_probability_pct": 5.0,
        "max_precipitation_mm_h": 1.0,
        "min_temperature_c": -5.0,
        "max_relative_humidity_pct": 95.0,
    },
    TaskEnum.BLADE_REPLACEMENT: {
        "min_duration_hours": 5,
        "max_mean_wind_speed_ms": 8.0,
        "max_wind_gusts_ms": 10.0,
        "max_lightning_probability_pct": 2.0,
        "max_precipitation_mm_h": 0.0,
        "min_temperature_c": -5.0,
        "max_relative_humidity_pct": 90.0,
    },
    TaskEnum.TOWER_NACELLE_INSPECTION: {
        "min_duration_hours": 2,
        "max_mean_wind_speed_ms": 12.0,
        "max_wind_gusts_ms": 15.0,
        "max_lightning_probability_pct": 5.0,
        "max_precipitation_mm_h": 2.0,
        "min_temperature_c": -10.0,
        "max_relative_humidity_pct": 98.0,
    },
    TaskEnum.CRANE_OPERATION: {
        "min_duration_hours": 4,
        "max_mean_wind_speed_ms": 9.0,
        "max_wind_gusts_ms": 11.0,
        "max_lightning_probability_pct": 1.0,
        "max_precipitation_mm_h": 0.5,
        "min_temperature_c": -5.0,
        "max_relative_humidity_pct": 95.0,
    },
    TaskEnum.MAJOR_CORRECTIVE_MAINTENANCE: {
        "min_duration_hours": 5,
        "max_mean_wind_speed_ms": 10.0,
        "max_wind_gusts_ms": 12.0,
        "max_lightning_probability_pct": 3.0,
        "max_precipitation_mm_h": 1.0,
        "min_temperature_c": -5.0,
        "max_relative_humidity_pct": 95.0,
    },
    TaskEnum.SITE_ACCESS_AUTHORIZATION: {
        "min_duration_hours": 1,
        "max_mean_wind_speed_ms": 15.0,
        "max_wind_gusts_ms": 18.0,
        "max_lightning_probability_pct": 10.0,
        "max_precipitation_mm_h": 5.0,
        "min_temperature_c": -15.0,
        "max_relative_humidity_pct": 100.0,
    },
}

class SafetyRulesEngine:
    """Deterministic threshold checker and continuous window calculator."""

    @classmethod
    def evaluate_task(
        cls,
        task: TaskEnum,
        hourly_records: List[HourlyForecastRecord],
    ) -> Tuple[ActionRecommendation, List[HourlySafetyStatus], List[WorkingWindow], List[str]]:
        rules = TASK_THRESHOLDS.get(task, TASK_THRESHOLDS[TaskEnum.BLADE_DELAMINATION_REPAIR])
        min_duration = rules["min_duration_hours"]

        timeline: List[HourlySafetyStatus] = []
        critical_hazards_set = set()

        # Step 1: Evaluate each individual hourly slot
        for record in hourly_records:
            violations = []
            if record.mean_wind_speed_ms >= rules["max_mean_wind_speed_ms"]:
                violations.append(f"Wind speed {record.mean_wind_speed_ms}m/s exceeds limit {rules['max_mean_wind_speed_ms']}m/s")
                critical_hazards_set.add("High Wind Speed")
            if record.wind_gusts_ms >= rules["max_wind_gusts_ms"]:
                violations.append(f"Wind gusts {record.wind_gusts_ms}m/s exceed limit {rules['max_wind_gusts_ms']}m/s")
                critical_hazards_set.add("Severe Wind Gusts")
            if record.lightning_probability_pct >= rules["max_lightning_probability_pct"]:
                violations.append(f"Lightning probability {record.lightning_probability_pct}% exceeds limit {rules['max_lightning_probability_pct']}%")
                critical_hazards_set.add("Lightning Threat")
            if record.precipitation_mm_h > rules["max_precipitation_mm_h"]:
                violations.append(f"Precipitation {record.precipitation_mm_h}mm/h exceeds limit {rules['max_precipitation_mm_h']}mm/h")
                critical_hazards_set.add("Precipitation / Rain")
            if record.temperature_c < rules["min_temperature_c"]:
                violations.append(f"Temperature {record.temperature_c}°C below minimum {rules['min_temperature_c']}°C")
                critical_hazards_set.add("Extreme Cold / Icing")
            if record.relative_humidity_pct > rules["max_relative_humidity_pct"]:
                violations.append(f"Relative humidity {record.relative_humidity_pct}% exceeds limit {rules['max_relative_humidity_pct']}%")
                critical_hazards_set.add("High Moisture / Humidity")

            timeline.append(
                HourlySafetyStatus(
                    timestamp=record.timestamp,
                    hour_offset=record.hour_offset,
                    is_safe=(len(violations) == 0),
                    violations=violations,
                )
            )

        # Step 2: Find continuous windows where all slots are safe
        safe_windows: List[WorkingWindow] = []
        current_streak = 0
        streak_start_idx = -1

        for idx, status in enumerate(timeline):
            if status.is_safe:
                if current_streak == 0:
                    streak_start_idx = idx
                current_streak += 1
            else:
                if current_streak >= min_duration:
                    safe_windows.append(
                        WorkingWindow(
                            start_time=timeline[streak_start_idx].timestamp,
                            end_time=timeline[streak_start_idx + current_streak - 1].timestamp,
                            duration_hours=current_streak,
                        )
                    )
                current_streak = 0
                streak_start_idx = -1

        # Check trailing streak
        if current_streak >= min_duration:
            safe_windows.append(
                WorkingWindow(
                    start_time=timeline[streak_start_idx].timestamp,
                    end_time=timeline[streak_start_idx + current_streak - 1].timestamp,
                    duration_hours=current_streak,
                )
            )

        # Step 3: Determine Action (GO, DELAY, NO_GO)
        if not safe_windows:
            action = ActionRecommendation.NO_GO
        elif safe_windows[0].start_time == timeline[0].timestamp:
            action = ActionRecommendation.GO
        else:
            action = ActionRecommendation.DELAY

        return action, timeline, safe_windows, list(critical_hazards_set)

safety_engine = SafetyRulesEngine()
