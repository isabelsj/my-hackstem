# ai-safety-advisor Specification

## Purpose

Generates natural language risk explanations and evaluates what-if scheduling queries using artificial intelligence.

## Requirements

### Requirement: Natural Language Risk Explanation
The system SHALL generate concise, human-readable explanations in English detailing why a task is permitted, delayed, or stopped.

#### Scenario: AI explanation generation
- **WHEN** a task recommendation is evaluated
- **THEN** system produces an explanation identifying specific weather hazards and safe operational hours

### Requirement: What-If Schedule Exploration
The system SHALL evaluate alternative task execution windows when requested by a technician or manager.

#### Scenario: Shift task to next day
- **WHEN** user submits a what-if query regarding shifting the task to the following day
- **THEN** system compares both days' weather windows and returns comparative safety advice
