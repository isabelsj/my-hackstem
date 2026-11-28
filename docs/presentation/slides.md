# AI Safety Field Assistant
## HackSTEM AI Safety Innovation for Wind-Farm Field Operations

**Author:** Siemens Energy Hackathon 2026  
**Date:** December 2026  
**Deliverable:** `docs/presentation/pitch-presentation.pdf`

---

## Slide 1: Cover — AI Safety Field Assistant
- **Category**: Siemens Energy HackSTEM Challenge • Field Safety Innovation
- **Subtitle**: Turning Multi-Horizon Weather Forecasts into Deterministic Go / No-Go Decisions & AI-Explained Safe Working Windows
- **Stack**: FastAPI + React Native (Expo) + Offline-First Engine + MyWeather&Energy API

---

## Slide 2: The Problem in the Field
- **Remote & Exposed Infrastructure**: Onshore and offshore wind turbine sites face sudden lightning strikes, high wind gusts, and extreme weather.
- **High-Risk Operations**: Technicians working at `100 m+` hub heights or curing delicate blade composites where high humidity or gusts are fatal or destructive.
- **Unreliable Connectivity**: Remote wind parks frequently suffer from dead zones with zero cellular coverage.
- **The Core Operational Question**:
  > **"Can I safely perform this task, at this place, at this time?"**

---

## Slide 3: Our Mission & Value Proposition
- **Not another generic weather app**: A purpose-built, role-aware field safety decision assistant.
- **Immediate Go / No-Go / Delay Decisions**: Zero ambiguity before climbing a tower or mobilizing a crane.
- **Contiguous Safe Working Windows**: Pinpoints exact continuous hours where every safety threshold holds simultaneously.
- **AI-Powered Risk Explainability**: Explains *why* a window is unsafe and recommends optimal alternatives.
- **Offline-First Resilience**: 100% operational safety evaluation even with zero internet connection.

---

## Slide 4: System Architecture Overview
- **Siemens MyWeather&Energy Ingestion**: Multi-horizon forecasts (wind speed, gusts, lightning probability, precipitation, temperature, humidity).
- **Deterministic Safety Rules Engine**: Evaluates strict operational thresholds per task with zero LLM hallucination risk.
- **AI Reasoning & What-If Layer**: Natural-language safety briefings and schedule offset comparisons (`+3h`, `+6h`, `+12h`).
- **Mobile-First React Native Client**: Cross-platform Expo app with local SQLite/AsyncStorage cache and trilingual UI (`EN`, `ES`, `DE`).

---

## Slide 5: Role-Aware Operational Scenarios
### Site Technician Tasks
- **Blade Delamination Repair (`3 h` window)**: Max wind `10 m/s`, gusts `12 m/s`, lightning `< 5%`, rain `< 1 mm/h`, humidity `<= 85%`.
- **Blade Replacement (`5 h` window)**: Max wind `8 m/s`, gusts `10 m/s`, lightning `< 2%`, `0 mm/h` rain.
- **Tower & Nacelle Inspection (`2 h` window)**: Max wind `12 m/s`, gusts `15 m/s`, lightning `< 5%`.

### Site Manager Tasks
- **Crane Operation (`4 h` window)**: Max wind `9 m/s`, gusts `11 m/s`, lightning `< 1%`, rain `< 0.5 mm/h`.
- **Major Corrective Maintenance (`5 h` window)**: Max wind `10 m/s`, gusts `12 m/s`, lightning `< 3%`.
- **Site Access & Authorization (`1 h` window)**: Max wind `15 m/s`, gusts `18 m/s`, lightning `< 10%`.

---

## Slide 6: The AI Advantage — Explainability & What-If Explorer
- **Transparent Decision Support**: Deterministic rules guarantee compliance; AI translates meteorological numbers into clear field briefings.
- **Example Field Briefing**:
  > *"DELAY required for Blade Delamination Repair. Current 08:00 UTC wind speed (12.0 m/s) and lightning risk (25%) exceed limits. Optimal 5-hour safe window opens from 12:00 to 17:00 UTC."*
- **Interactive What-If Exploration**: Instant side-by-side risk comparison across `+3h`, `+6h`, and `+12h` schedule shifts.

---

## Slide 7: Scalability, Cost Efficiency & Offline Resilience
- **Zero-Cost Routine Checks**: Deterministic sliding-window evaluator runs locally or on lightweight backend in `< 5 ms`.
- **Strategic AI Invocation**: LLM synthesis is triggered only for narrative briefings and complex schedule trade-offs, slashing token costs by `90%+`.
- **Offline-First Architecture**: Automatic background caching of 48-hour forecasts guarantees uninterrupted safety evaluations in dead zones.

---

## Slide 8: Hackathon to Incubathon Roadmap
- **Phase 1 — Hackathon Prototype (Dec 2026)**:
  - End-to-end FastAPI backend + React Native Expo mobile app, deterministic Go/No-Go engine, AI explainer, What-If explorer, and offline fallback.
- **Phase 2 — Incubathon Pilot (Jan – Jun 2027)**:
  - Live Siemens MyWeather&Energy enterprise API & SSO integration.
  - Multi-turbine SCADA telemetry correlation and push lightning alerts.
  - Field validation with Siemens Energy wind service crews across Europe.
