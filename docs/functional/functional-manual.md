# Functional Analysis & User Guide
## Operational Manual for Wind-Farm Field Safety Assistant

**Author:** Siemens Energy HackSTEM Team  
**Date:** December 2026  
**Deliverable:** `docs/functional/functional-manual.pdf`

---

## Table of Contents

1. [Introduction & Operational Purpose](#1-introduction--operational-purpose)
2. [User Personas & Field Responsibilities](#2-user-personas--field-responsibilities)
   - [2.1 Site Technician ("Alex")](#21-site-technician-alex)
   - [2.2 Site Manager ("Elena")](#22-site-manager-elena)
3. [Operational Tasks & Hazard Scenarios](#3-operational-tasks--hazard-scenarios)
   - [3.1 Six Standard Siemens Energy Scenarios](#31-six-standard-siemens-energy-scenarios)
   - [3.2 Decision States: GO, DELAY, and NO-GO](#32-decision-states-go-delay-and-no-go)
4. [Application Screens & User Experience](#4-application-screens--user-experience)
   - [4.1 Screen 1: Header, Wind Farm Context & Connectivity Badge](#41-screen-1-header-wind-farm-context--connectivity-badge)
   - [4.2 Screen 2: Role Switcher & Operational Task Selector](#42-screen-2-role-switcher--operational-task-selector)
   - [4.3 Screen 3: Safety Assessment Banner & AI Briefing](#43-screen-3-safety-assessment-banner--ai-briefing)
   - [4.4 Screen 4: Interactive "What-If" Schedule Explorer](#44-screen-4-interactive-what-if-schedule-explorer)
   - [4.5 Screen 5: Offline Mode & Local Cache Resilience](#45-screen-5-offline-mode--local-cache-resilience)
5. [Standard Operating Procedure (Step-by-Step Field Workflow)](#5-standard-operating-procedure-step-by-step-field-workflow)

---

## 1. Introduction & Operational Purpose

This operational manual outlines the business processes, user personas, operational tasks, and screen interactions for the **AI-Powered Field Safety Assistant**.

The application is tailored for field personnel servicing onshore and offshore wind turbines. It provides immediate, clear, and actionable safety recommendations to answer:

> [!IMPORTANT]
> **"Can I safely perform this task, at this place, at this time?"**

---

## 2. User Personas & Field Responsibilities

### 2.1 Site Technician ("Alex")
- **Profile**: Highly skilled technician working at heights (`100 m+`) and inside turbine blades.
- **Primary Need**: Quick, high-contrast, one-glance mobile interface displaying Go / No-Go status and optimal work windows before starting a climb.
- **Working Conditions**: Wearing heavy PPE and safety gear, exposed to glare and severe weather, frequently operating in low-connectivity or dead-zone areas.

### 2.2 Site Manager ("Elena")
- **Profile**: Operational coordinator responsible for overall wind park safety, crane dispatch, and subcontractor logistics.
- **Primary Need**: Multi-task overview across the wind park, scheduling optimization, and what-if scenario planning to prevent costly abortive crane mobilizations.

---

## 3. Operational Tasks & Hazard Scenarios

### 3.1 Six Standard Siemens Energy Scenarios

The system supports six standard operational scenarios defined by Siemens Energy:

```text
+-------------------------------------------------------------------------+
|                     OPERATIONAL TASKS BREAKDOWN                         |
+-------------------------------------------------------------------------+
|                                                                         |
|  SITE TECHNICIAN TASKS:                                                 |
|  [1] Blade Delamination Repair (3h Continuous Window)                   |
|      - Critical Risks: Humidity (>85%), Lightning (<5%), Wind (>10 m/s) |
|  [2] Blade Replacement (5h Continuous Window)                           |
|      - Critical Risks: Wind gusts (>10 m/s), Zero Rain, Lightning (<2%) |
|  [3] Tower / Nacelle Inspection (2h Continuous Window)                  |
|      - Critical Risks: Lightning (<5%), Gusts (>15 m/s), Thermal stress |
|                                                                         |
|  SITE MANAGER TASKS:                                                    |
|  [4] Crane Operation (4h Continuous Window)                             |
|      - Critical Risks: Wind gusts (>11 m/s), Lightning (<1%), Rain      |
|  [5] Major Corrective Maintenance (5h Continuous Window)                |
|      - Critical Risks: Sustained gusts (>12 m/s), Icing, Precipitation  |
|  [6] Site Access & Authorization (1h+ Working Period Window)            |
|      - Critical Risks: Road access flooding, Lightning (<10%), Storm    |
+-------------------------------------------------------------------------+
```

### 3.2 Decision States: GO, DELAY, and NO-GO

| Status Indicator | Visual Color | Operational Meaning | Required Field Action |
| :--- | :--- | :--- | :--- |
| **`[GO]`** | Emerald Green | Current weather and contiguous hours satisfy all task thresholds. | Proceed with work permit and execute task within the indicated safe window. |
| **`[DELAY]`** | Amber / Orange | Current hour violates at least one threshold, but a safe window opens later in the forecast horizon. | Stand down temporarily; schedule mobilization for the recommended future window. |
| **`[NO-GO]`** | Crimson Red | Persistent hazardous weather prevents any contiguous safe window across the forecast horizon. | Cancel task for the current period; use What-If Explorer to evaluate upcoming days. |

---

## 4. Application Screens & User Experience

### 4.1 Screen 1: Header, Wind Farm Context & Connectivity Badge
- **Header**: Active Wind Farm Location (`Hardegsen Wind Park, DE - 51.65°N, 9.83°E`) and Connectivity Status Badge (`ONLINE` / `OFFLINE`).
- **Language Switcher**: Instant toggle between English (`EN`), Spanish (`ES`), and German (`DE`).

### 4.2 Screen 2: Role Switcher & Operational Task Selector
- **Role Switcher**: Filters operational tasks between **Site Technician** and **Site Manager**.
- **Task Selector Cards**: Interactive deck displaying standard maintenance tasks with minimum duration badges (e.g. `3h`, `5h`, `4h`).

### 4.3 Screen 3: Safety Assessment Banner & AI Briefing
- **Decision Banner**: High-visibility status card showing `GO`, `DELAY`, or `NO-GO` along with the exact safe operational window (e.g., `12:00 – 17:00 UTC`).
- **Triggering Hazards List**: Explicit breakdown of any threshold violations at the current timestamp (e.g., `Wind speed 12.0 m/s exceeds 10.0 m/s limit`).
- **AI Safety Briefing Box**: Clear summary in plain language explaining the meteorological trend and operational guidance.

### 4.4 Screen 4: Interactive "What-If" Schedule Explorer
- Allows technicians or managers to simulate shifting a task by `+3h`, `+6h`, or `+12h`.
- Displays comparative decision status, violation count, and AI trade-off recommendation.

### 4.5 Screen 5: Offline Mode & Local Cache Resilience
- Automatically activates when cellular connectivity drops or when toggled for field testing.
- Displays a persistent amber warning banner: `OFFLINE MODE (Using Cached Forecast)`.
- Full threshold evaluation and safe window calculation remain 100% functional on-device.

---

## 5. Standard Operating Procedure (Step-by-Step Field Workflow)

1. **Pre-Climb / Pre-Dispatch Check**: Open the HackSTEM Field Safety Assistant before issuing a work permit or climbing a turbine.
2. **Verify Park & Connectivity**: Confirm the active wind park location and check whether the forecast is live (`ONLINE`) or cached (`OFFLINE`).
3. **Select Role & Task**: Choose **Site Technician** or **Site Manager**, then tap the specific maintenance operation.
4. **Review Decision & Safe Window**:
   - If **`GO`**, note the safe end timestamp and proceed with safety protocols.
   - If **`DELAY`**, review the recommended future window and hold mobilization until conditions clear.
   - If **`NO-GO`**, open the **What-If Schedule Explorer** to identify an alternative shift.
