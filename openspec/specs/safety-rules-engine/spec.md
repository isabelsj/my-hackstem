# safety-rules-engine Specification

## Purpose

Evaluates task-specific weather thresholds and identifies safe, continuous working windows to determine Go, No-Go, or Delay recommendations.

## Requirements

### Requirement: Threshold Evaluation by Task
The system SHALL evaluate forecast weather parameters against predefined safety thresholds for specific field maintenance activities.

#### Scenario: Condition violates threshold
- **WHEN** wind speed or lightning probability exceeds the threshold for blade repair
- **THEN** system marks that hourly slot as unsafe for the selected task

### Requirement: Continuous Working Window Calculation
The system SHALL determine whether all safety criteria are continuously satisfied for the minimum duration required by the activity.

#### Scenario: Safe window identified
- **WHEN** weather parameters remain within safe limits for at least 3 consecutive hours for a 3-hour blade delamination repair
- **THEN** system returns a Go status with the earliest recommended start and end time window

#### Scenario: Insufficient continuous duration
- **WHEN** weather parameters are safe for only 1 hour followed by severe lightning risk
- **THEN** system returns a No-Go or Delay recommendation with risk explanations
