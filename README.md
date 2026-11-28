# HackSTEM AI Safety Assistant for Field Operations

An AI-powered, mobile-first field safety assistant designed for wind-farm technicians and site managers operating in remote, low-connectivity environments. Built for the **Siemens Energy HackSTEM AI Safety Challenge**.

---

## 🌟 Overview

Field technicians face severe meteorological hazards (wind gusts, lightning, temperature extremes, precipitation) when servicing wind turbines. This assistant turns multi-horizon weather forecast data from the **Siemens MyWeather&Energy API** into role-aware, task-specific safety guidance:
- **Go / No-Go / Delay Recommendations**: Calculates exact safe operational windows (e.g. minimum continuous hours required for blade repairs, tower inspections, or crane lifts).
- **AI-Powered Explainability**: Contextualizes weather hazards and explains risks in clear natural language.
- **Interactive "What-If" Planning**: Explores alternative time slots and dates when immediate conditions are unsafe.
- **Offline-First Resilience**: Stores forecasts and rule evaluations locally on mobile devices for operation in remote areas with zero connectivity.

---

## 📂 Monorepo Architecture

This project is organized as a modular monorepo:

```
my-hackstem/
├── docs/                       # Docs-as-code: Zero-LaTeX Editorial HTML5 & PDF pipeline
│   ├── technical/              # Technical analysis, architecture & specs (.md, .html, .pdf)
│   ├── functional/             # Functional manual & technician user guide (.md, .html, .pdf)
│   └── presentation/           # Pitch presentation 16:9 slides (.md, .html, .pdf)
│
├── src/
│   ├── backend/                # Python 3.10+ FastAPI backend
│   │   ├── app/                # API routes, safety rules engine & AI advisors
│   │   └── tests/              # Unit and integration test suite
│   │
│   └── mobile/                 # React Native (Expo) mobile application
│       ├── src/                # Screens, components, offline storage & i18n
│       └── tests/              # Mobile tests and linters
│
├── deploy/                     # Docker and deployment configurations
│   ├── docker-compose.yml      # Local backend & mock service runner
│   └── Dockerfile.backend      # Backend container definition
│
├── scripts/                    # Automation utilities
│   ├── generate_html_pdf.py    # Editorial HTML5/CSS3 + Headless Chrome + pypdf compiler
│   └── build-docs.sh           # Automated PDF documentation build entrypoint
│
├── openspec/                   # OpenSpec specifications and changes
└── README.md                   # Project documentation and guide
```

---

## 🛠️ Technology Stack

- **Backend**: Python 3.10+, FastAPI, Pydantic v2, Uvicorn, AI LLM wrapper.
- **Frontend**: React Native, Expo SDK, TypeScript, Expo SQLite / AsyncStorage, i18next (EN, ES, DE).
- **Documentation**: Zero-LaTeX Docs-as-code via Python HTML5/CSS3 Editorial Generator (`@page` print layout), Headless Google Chrome, and `pypdf` Document Outlines.
- **Specification**: OpenSpec (`spec-driven` schema).

---

## 🚀 Quick Start

### 1. Document Compilation (Editorial HTML5 & PDFs)
Compile the three required PDF deliverables (`technical-analysis.pdf`, `functional-manual.pdf`, `pitch-presentation.pdf`) and their intermediate editorial HTML files without any LaTeX dependency:
```bash
$ bash scripts/build-docs.sh
# Or invoke the Python compiler directly:
$ src/backend/.venv/bin/python3 scripts/generate_html_pdf.py
```

### 2. Backend (FastAPI)
```bash
$ cd src/backend
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
$ uvicorn app.main:app --reload --port 8000
INFO:     Will watch for changes in these directories: ['/Users/miguel/git/my-hackstem/src/backend']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [7387] using StatReload
INFO:     Started server process [7390]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```
API documentation available at `http://localhost:8000/docs`.

### 3. Mobile Application (React Native Expo)
```bash
$ cd src/mobile
$ npm install
$ npm start
> hackstem-field-safety-assistant@1.0.0 start
> expo start

Starting project at /Users/miguel/git/my-hackstem/src/mobile
Starting Metro Bundler

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
█ ▄▄▄▄▄ █   █▄▀▀▄██ ▄▄▄▄▄ █
█ █   █ █ ▀▄ █▀▄ ██ █   █ █
█ █▄▄▄█ █▀██▀▀█▀▄██ █▄▄▄█ █
█▄▄▄▄▄▄▄█▄▀▄█ █▄█▄█▄▄▄▄▄▄▄█
█▄ ██  ▄▀▀▀▀▄▀█▄ ███ ▀▄▄ ▄█
█▀ ██▄█▄▄▄█▀ ▄██ ▀▀ █▄  ▀██
█ ▀ █▀▄▄█ ▀▄█▄▀▄▀▄▀▄▀▀▄ ▀██
███▄█▄█▄▀▀▄██▀██▄▄▄█▄▀ ▀███
█▄▄████▄▄ ▀ ▄▀█▄▄ ▄▄▄ ▀ ▄▄█
█ ▄▄▄▄▄ █▀ █ ▄██▀ █▄█ ▀▀█▀█
█ █   █ █▄ ██▄▀▄█▄▄ ▄▄▀   █
█ █▄▄▄█ █▀▄▀█▀█▀▄██▄▀█▀▀ ██
█▄▄▄▄▄▄▄█▄█▄▄▄▄▄████▄▄▄▄▄▄█

› Scan the QR code above to open in Expo Go.
› Metro: exp://192.168.1.49:8081

› Using Expo Go (Press s to switch to development build)
› Press ? │ show all commands

Logs for your project will appear below.
```
Scan the QR code with **Expo Go** on Android or iOS to test on a physical mobile device.

### 4. Docker Deployment
```bash
$ docker compose -f deploy/docker-compose.yml up --build
```

---

## 🌐 Language Policy
Per project requirements, all code comments, docstrings, README files, OpenSpec specifications, and generated PDF reports are authored in **English**.

## 📋 Manage your specs
You can use the OpenSpec CLI or the OpenSpec UI to manage your specs in real time.

Install OpenSpec UI 
```shell
$ npm install -g @fission-ai/openspec@1.16.0
```

Start openspec ui 
```shell
$ npx openspecui@^16
```

![Openspec UI](./images/openspec-ui.png)

## 🔗 Some links

- [OpenSpec UI](https://www.openspecui.com/en/): OpenSpec UI Portal
