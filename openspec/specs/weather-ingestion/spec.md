# weather-ingestion Specification

## Purpose

Provides meteorological data ingestion from the Siemens MyWeather&Energy service and local mock fallback fixtures for wind-farm sites.

## Requirements

### Requirement: Weather Data Ingestion
The system SHALL ingest multi-horizon meteorological forecast data for a specified wind-farm geographic location and time window.

#### Scenario: Successful forecast fetch
- **WHEN** client requests weather forecast for a valid location and 24-hour horizon
- **THEN** system returns normalized forecast records containing wind speed, gusts, lightning probability, precipitation, temperature, and relative humidity

### Requirement: Mock Weather Provider
The system SHALL provide mock weather data fixtures when the live Siemens Energy API credentials or network connection are unavailable.

#### Scenario: Fallback to mock data
- **WHEN** live weather API is unreachable or mock mode is enabled
- **THEN** system returns synthetic forecast data adhering to the normalized weather schema without raising an unhandled error
