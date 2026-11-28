# Proposal: Project Scaffold, Monorepo Architecture, and Core Specifications

## Why

Wind-farm technicians operate in remote, hazardous, and low-connectivity environments where severe weather (high winds, lightning, extreme temperatures, precipitation) directly endangers worker safety and delays maintenance tasks. In the HackSTEM AI Safety Challenge for Siemens Energy, we need to prototype a mobile-first, AI-powered field safety assistant that ingests weather forecast data (Siemens MyWeather&Energy API), computes task-specific safe working windows (Go / No-Go / Delay), explains risks clearly, works offline, and scales cost-effectively.

To execute this project with rigorous engineering standards, we need to establish the foundational monorepo architecture, Docs-as-code PDF compilation toolchain, and formal OpenSpec capability specifications across backend (FastAPI), mobile frontend (React Native Expo), and technical/functional deliverables.

## What Changes

- Establish a modular **Monorepo** structure organizing the codebase (`src/backend`, `src/mobile`), documentation pipeline (`docs/`), deployment scripts (`deploy/`), and OpenSpec specifications (`openspec/`).
- Define the **Docs-as-code pipeline** using Markdown, Pandoc, and XeLaTeX/Beamer to compile three required English PDF deliverables:
  - Technical Analysis & Architecture Document (`docs/technical/technical-analysis.pdf`)
  - Functional Analysis & User Guide (`docs/functional/functional-manual.pdf`)
  - Pitch Presentation Slides (`docs/presentation/pitch-presentation.pdf`)
- Setup Python FastAPI backend architecture skeleton supporting weather data ingestion, threshold-based safety evaluation, and LLM-powered risk explanation.
- Setup React Native (Expo) mobile application skeleton configured for iOS/Android, offline storage/caching, and multilingual UI support (i18n).
- Mandate English as the primary language across all code comments, docstrings, README files, OpenSpec specifications, and generated PDF documentation.

## Capabilities

### New Capabilities
- `weather-ingestion`: Ingestion and normalization of multi-horizon forecast data (wind speed, gusts, lightning probability, precipitation, temperature, relative humidity) from Siemens MyWeather&Energy API with local mock fixtures for offline development and testing.
- `safety-rules-engine`: Role- and task-specific safety threshold evaluations (e.g., blade repair, tower inspection, crane operation) calculating safe operational windows (minimum continuous hours) and Go / No-Go / Delay decisions.
- `ai-safety-advisor`: Context-aware AI explanation layer translating raw meteorological parameters and rule results into actionable safety guidance and handling "what-if" scheduling inquiries.
- `offline-data-sync`: Client-side caching strategy enabling wind-farm technicians to store forecast windows locally and operate safely in zero- or low-connectivity conditions.
- `documentation-toolchain`: Automated compilation pipeline transforming Markdown source files into executive-grade PDF reports and presentation decks.

### Modified Capabilities
<!-- None: This is the initial baseline project setup -->

## Impact

- **Repository Layout**: Monorepo layout containing `src/backend`, `src/mobile`, `deploy/`, `docs/`, and `scripts/`.
- **Backend Stack**: Python 3.10+, FastAPI, Pydantic v2, Uvicorn, and LLM client abstraction.
- **Mobile Stack**: Node.js v24, React 19.3, React Native 0.88, Expo SDK 58 (with `expo-splash-screen` plugin and dedicated `index.ts` root entrypoint), TypeScript 6 (`bundler` module resolution extending `expo/tsconfig.base`), local persistent storage, and i18n support.
- **Documentation Toolchain**: Pandoc, XeLaTeX, Beamer, and shell build scripts for automated PDF rendering.
- **Language Policy**: 100% English requirement enforced for all project artifacts, codebases, and documentation.
