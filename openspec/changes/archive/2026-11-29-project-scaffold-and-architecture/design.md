# Design: Project Architecture and Scaffold

## Context

See `proposal.md` for motivation and system scope.

The project targets the HackSTEM Siemens Energy AI Safety Challenge, requiring a unified system delivering:
1. Three executive PDF deliverables: Technical Analysis, Functional User Manual, and Pitch Presentation.
2. An operational prototype composed of a Python FastAPI backend and a React Native Expo mobile frontend.
3. Offline-first resilience for remote wind-farm field work with low network connectivity.

## Goals / Non-Goals

**Goals:**
- Provide a clean monorepo structure separating mobile, backend, documentation, and deployment concerns.
- Implement a Docs-as-code compilation pipeline leveraging local Pandoc and XeLaTeX/Beamer to produce professional PDF artifacts from Markdown sources.
- Establish decoupled backend services for weather data ingestion, threshold rule evaluation, and AI-driven explainability.
- Provide a mobile-first UI architecture optimized for field technicians, supporting local persistence and multi-language localization (EN default, ES, DE).
- Guarantee all codebase artifacts, documentation, and specs are written in English.

**Non-Goals:**
- Production-grade Kubernetes orchestration or enterprise IAM integration (out of scope for hackathon prototype).
- Full live sensor telemetry ingestion from physical turbine SCADA systems (the prototype uses weather forecast data and task parameters).

## Decisions

### 1. Monorepo Organization
- **Choice**: Single unified Git repository containing `src/backend`, `src/mobile`, `docs/`, `deploy/`, and `openspec/`.
- **Rationale**: Eliminates cross-repository version drift between documentation, specs, mobile app, and backend APIs. Simplifies Antigravity CLI agent orchestration and provides a single repository link for the hackathon jury.
- **Alternatives considered**: Multi-repository (Polyrepo). Rejected due to high synchronization overhead and fragmented delivery during rapid hackathon/incubathon development.

### 2. Backend Stack: Python & FastAPI
- **Choice**: Python 3.10+ with FastAPI, Pydantic v2, and Uvicorn.
- **Rationale**: High performance asynchronous I/O, automatic OpenAPI/Swagger documentation, native JSON serialization, and optimal compatibility with AI/LLM SDKs and meteorological data manipulation libraries.
- **Alternatives considered**: Flask or Django. Flask lacks native async and automatic OpenAPI validation; Django introduces unnecessary heavyweight ORM/admin overhead for a lightweight REST/AI service.

### 3. Mobile Client: React Native with Expo SDK
- **Choice**: React Native (`0.88.x`) with React (`19.3.x`), Expo SDK (`58.x`, configured with the `expo-splash-screen` plugin), and TypeScript (`6.0.x`, extending `expo/tsconfig.base` with `bundler` module resolution), initialized via a dedicated `src/mobile/index.ts` entrypoint calling `registerRootComponent(App)`.
- **Rationale**: Ensures compatibility with current Expo Go runtimes on macOS/iOS/Android, avoids Metro/Expo entrypoint resolution issues by separating root registration (`index.ts`) from the root component (`App.tsx`), enables rapid cross-platform deployment without complex native build tooling, and supports offline persistent storage.
- **Alternatives considered**: Flutter (Dart) or Pure Native (Swift/Kotlin). React Native with TypeScript shares data structures and concepts easily across the stack, and Expo offers fast prototyping.

### 4. Docs-as-Code Pipeline: Pandoc + XeLaTeX / Beamer
- **Choice**: Markdown source files compiled to PDF using local Pandoc and XeLaTeX / Beamer.
- **Rationale**: Antigravity agents can easily generate, edit, and review structured Markdown. Local compilation generates high-quality PDFs with custom typography, syntax highlighting, and reproducible layouts.
- **Alternatives considered**: Google Docs/Canva or manual exports. These cannot be managed, updated, or validated programmatically via CLI.

### 5. Offline Storage & Resilience Strategy
- **Choice**: Local SQLite / Persistent Storage on mobile client with local fallback rule evaluation.
- **Rationale**: Field technicians frequently lose connectivity in remote wind-farm sites. Caching the latest weather forecast and rule definitions locally allows the client to evaluate Go/No-Go conditions even when severed from the backend.
- **Alternatives considered**: Online-only cloud evaluation. Rejected because low-connectivity resilience is an explicit evaluation criterion.

### 6. English-Only Standardization
- **Choice**: 100% English for all code, comments, documentation, and generated PDFs.
- **Rationale**: Ensures international standard compliance across Siemens Energy evaluation teams in Spain, Germany, and Denmark.

## Risks / Trade-offs

- **[Risk]**: Live Siemens Energy API access may be delayed, intermittent, or credential-locked during development.  
  → **Mitigation**: Implement a robust mock weather provider and offline dataset fixtures matching the exact API response contract.
- **[Risk]**: XeLaTeX compilation may fail if required LaTeX packages or fonts are missing in minimal environments.  
  → **Mitigation**: Supply lightweight fallback templates and a validation check in `scripts/build-docs.sh`.
- **[Risk]**: LLM responses may exhibit latency or cost spikes in production.  
  → **Mitigation**: Implement rule-based deterministic threshold calculation first; utilize AI specifically for natural language synthesis, summaries, and complex what-if explorations.

## Migration Plan

1. Initialize repository directory hierarchy (`docs/`, `src/backend/`, `src/mobile/`, `deploy/`, `scripts/`).
2. Scaffold backend virtual environment and base FastAPI application with mock weather service.
3. Scaffold Expo mobile application skeleton with navigation and offline storage structure.
4. Establish Docs-as-code templates and the `scripts/build-docs.sh` build script.
5. Author the Markdown chapters for the Technical Analysis, Functional Manual, and Pitch Presentation, then compile them to PDF.
