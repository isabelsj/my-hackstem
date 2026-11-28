# Tasks

## 1. Monorepo Scaffolding & Directory Setup

- [x] 1.1 Create the directory hierarchy (`docs/technical`, `docs/functional`, `docs/presentation`, `docs/templates`, `src/backend`, `src/mobile`, `deploy`, `scripts`) and verify directory presence.
- [x] 1.2 Update the root `README.md` in English with architecture overview, monorepo map, requirements, and quick-start instructions.

## 2. Docs-as-Code Pipeline & PDF Compilation

- [x] 2.1 Set up compilation templates and styles in `docs/templates/` for technical documents and Beamer presentation slides.
- [x] 2.2 Create the compilation script `scripts/build-docs.sh` with executable permissions and verify dependency checks for Pandoc and XeLaTeX.
- [x] 2.3 Author the Technical Analysis & Architecture document in `docs/technical/` and verify that `technical-analysis.pdf` compiles successfully.
- [x] 2.4 Author the Functional Analysis & User Guide in `docs/functional/` and verify that `functional-manual.pdf` compiles successfully.
- [x] 2.5 Author the Pitch Presentation slides in `docs/presentation/` and verify that `pitch-presentation.pdf` compiles successfully.

## 3. Backend (FastAPI) Foundation

- [x] 3.1 Initialize Python FastAPI project structure in `src/backend` with `requirements.txt`, environment config, and application entrypoint.
- [x] 3.2 Implement normalized weather forecast data models and the mock weather service in `src/backend/app/services/weather_client.py` with unit tests.
- [x] 3.3 Implement the safety threshold rules engine in `src/backend/app/services/safety_evaluator.py` evaluating working windows and Go/No-Go recommendations.
- [x] 3.4 Implement the AI explanation and what-if exploration service in `src/backend/app/services/llm_explainer.py` with FastAPI endpoint routes.

## 4. Mobile Client (React Native Expo) Foundation

- [x] 4.1 Scaffold React Native Expo application in `src/mobile` (Expo SDK 58, React 19.3, React Native 0.88, TypeScript 6 extending `expo/tsconfig.base`, `expo-splash-screen` plugin, and `index.ts` root entrypoint via `registerRootComponent`) and verify configuration files.
- [x] 4.2 Implement the offline caching and storage module in `src/mobile/src/storage/` and verify forecast read/write operations.
- [x] 4.3 Configure multi-language localization (i18n) with English as primary default alongside Spanish and German translation files.
- [x] 4.4 Build the primary UI views (task selector, Go/No-Go safety window indicator, and offline fallback banner).

## 5. Deployment & System Verification

- [x] 5.1 Create `deploy/docker-compose.yml` and `Dockerfile.backend` for containerized local execution.
- [x] 5.2 Execute full end-to-end verification: build all three PDF documents, run backend unit tests, and validate mobile client linting.

## Workflow follow-up

- Review generated PDF deliverables and confirm alignment with HackSTEM evaluation criteria.
- Prepare demo screencast and repository for hackathon submission.
