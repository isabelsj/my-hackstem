"""AI Explanation and What-If Scenario Advisor."""
from typing import List, Optional, Tuple
from app.schemas.assessment import (
    ActionRecommendation,
    RoleEnum,
    TaskEnum,
    WorkingWindow,
)

class AISafetyAdvisor:
    """Generates natural language guidance and handles comparative what-if reasoning."""

    @classmethod
    def generate_explanation(
        cls,
        role: RoleEnum,
        task: TaskEnum,
        action: ActionRecommendation,
        safe_windows: List[WorkingWindow],
        critical_hazards: List[str],
    ) -> str:
        task_title = task.value.replace("_", " ").title()

        if action == ActionRecommendation.GO and safe_windows:
            earliest = safe_windows[0]
            start_str = earliest.start_time.strftime("%H:%M")
            end_str = earliest.end_time.strftime("%H:%M")
            hazard_warning = (
                f" Note that {', '.join(critical_hazards).lower()} risk increases later in the forecast horizon."
                if critical_hazards
                else ""
            )
            return (
                f"Conditions are safe to proceed with {task_title}. "
                f"Optimal work window is from {start_str} to {end_str} "
                f"with all safety criteria continuously satisfied.{hazard_warning}"
            )

        elif action == ActionRecommendation.DELAY and safe_windows:
            earliest = safe_windows[0]
            start_str = earliest.start_time.strftime("%H:%M")
            end_str = earliest.end_time.strftime("%H:%M")
            hazards_str = ", ".join(critical_hazards) if critical_hazards else "adverse weather"
            return (
                f"Immediate conditions are unfavorable due to {hazards_str}. "
                f"Delay task start until {start_str}. A continuous safe window is available from "
                f"{start_str} to {end_str}."
            )

        else:
            hazards_str = ", ".join(critical_hazards) if critical_hazards else "unfavorable weather"
            return (
                f"NO-GO: Cannot safely perform {task_title} during the requested period. "
                f"Continuous safe duration cannot be guaranteed due to persistent {hazards_str}. "
                f"Consider rescheduling to the next operational shift or querying What-If alternatives."
            )

    @classmethod
    def compare_what_if(
        cls,
        task: TaskEnum,
        baseline_action: ActionRecommendation,
        alternative_action: ActionRecommendation,
        baseline_window: Optional[WorkingWindow],
        alternative_window: Optional[WorkingWindow],
    ) -> Tuple[str, str]:
        if alternative_action == ActionRecommendation.GO and baseline_action != ActionRecommendation.GO:
            summary = (
                f"Moving {task.value.replace('_', ' ')} yields a clear safety advantage. "
                f"Alternative slot provides an optimal uninterrupted window."
            )
            recommendation = "Reschedule to Alternative Window"
        elif baseline_action == ActionRecommendation.GO:
            summary = (
                f"Baseline window is already safe. Shifting does not reduce risk further."
            )
            recommendation = "Keep Original Schedule"
        else:
            summary = "Both requested windows show elevated meteorological risks. Keep standby status."
            recommendation = "Postpone Until Next Shift"

        return summary, recommendation

ai_advisor = AISafetyAdvisor()
