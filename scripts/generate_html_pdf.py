#!/usr/bin/env python3
# =============================================================================
# scripts/generate_html_pdf.py
# Generates the editorial HTML5 documents and compiles the 3 HackSTEM PDFs:
#   1. docs/technical/technical-analysis.html   -> docs/technical/technical-analysis.pdf
#   2. docs/functional/functional-manual.html   -> docs/functional/functional-manual.pdf
#   3. docs/presentation/pitch-presentation.html -> docs/presentation/pitch-presentation.pdf
# Zero LaTeX / Zero Pandoc pipeline (HTML5/CSS3 + Headless Chrome + pypdf Outlines)
# =============================================================================
import os
import shutil
import subprocess
import sys

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCS_DIR = os.path.join(WORKSPACE_DIR, "docs")

TECH_HTML_PATH = os.path.join(DOCS_DIR, "technical", "technical-analysis.html")
TECH_PDF_PATH = os.path.join(DOCS_DIR, "technical", "technical-analysis.pdf")

FUNC_HTML_PATH = os.path.join(DOCS_DIR, "functional", "functional-manual.html")
FUNC_PDF_PATH = os.path.join(DOCS_DIR, "functional", "functional-manual.pdf")

PRES_HTML_PATH = os.path.join(DOCS_DIR, "presentation", "pitch-presentation.html")
PRES_PDF_PATH = os.path.join(DOCS_DIR, "presentation", "pitch-presentation.pdf")


def build_a4_css(footer_left_text: str) -> str:
    return rf"""
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');

    @page {{
      size: A4 portrait;
      margin: 18mm 14mm 18mm 14mm;
      @bottom-right {{
        content: "Page " counter(page);
        font-family: 'Inter', sans-serif;
        font-size: 8pt;
        color: #64748b;
      }}
      @bottom-left {{
        content: "{footer_left_text}";
        font-family: 'Inter', sans-serif;
        font-size: 8pt;
        color: #64748b;
      }}
    }}

    * {{
      box-sizing: border-box;
    }}

    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 10pt;
      line-height: 1.55;
      color: #1e293b;
      background-color: #ffffff;
      margin: 0;
      padding: 0;
    }}

    /* Cover Page */
    .cover {{
      page-break-after: always;
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 90vh;
      padding: 40px 20px;
    }}

    .badge-k8s {{
      display: inline-block;
      align-self: flex-start;
      background-color: #e0f2fe;
      color: #0369a1;
      font-weight: 700;
      font-size: 9pt;
      padding: 6px 14px;
      border-radius: 9999px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 24px;
    }}

    .cover h1 {{
      font-size: 28pt;
      font-weight: 800;
      line-height: 1.15;
      color: #0f172a;
      margin: 0 0 16px 0;
    }}

    .cover h1 span {{
      color: #326ce5;
    }}

    .cover .subtitle {{
      font-size: 14pt;
      font-weight: 400;
      color: #475569;
      margin-bottom: 40px;
      line-height: 1.4;
    }}

    .cover-meta {{
      border-top: 2px solid #e2e8f0;
      padding-top: 24px;
      margin-top: 40px;
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
    }}

    .meta-item {{
      font-size: 9.5pt;
    }}

    .meta-label {{
      color: #64748b;
      font-weight: 500;
      text-transform: uppercase;
      font-size: 8pt;
      letter-spacing: 0.05em;
    }}

    .meta-val {{
      color: #0f172a;
      font-weight: 600;
      margin-top: 2px;
    }}

    /* Headings */
    h2 {{
      font-size: 16pt;
      font-weight: 700;
      color: #0f172a;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 6px;
      margin-top: 28px;
      margin-bottom: 14px;
      page-break-after: avoid;
    }}

    .section-banner {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #ffffff;
      padding: 16px 20px;
      border-radius: 8px;
      margin-top: 30px;
      margin-bottom: 20px;
      page-break-after: avoid;
    }}

    .section-banner h2 {{
      color: #ffffff;
      border: none;
      padding: 0;
      margin: 0;
      font-size: 16pt;
    }}

    .section-banner p {{
      color: #93c5fd;
      margin: 4px 0 0 0;
      font-size: 9pt;
    }}

    h3 {{
      font-size: 12pt;
      font-weight: 600;
      color: #1e3a8a;
      margin-top: 20px;
      margin-bottom: 8px;
      page-break-after: avoid;
    }}

    h4 {{
      font-size: 10.5pt;
      font-weight: 600;
      color: #334155;
      margin-top: 14px;
      margin-bottom: 6px;
      page-break-after: avoid;
    }}

    p {{
      margin-top: 0;
      margin-bottom: 10px;
    }}

    ul, ol {{
      margin-top: 0;
      margin-bottom: 12px;
      padding-left: 22px;
    }}

    li {{
      margin-bottom: 4px;
    }}

    /* Code & Terminal Blocks */
    pre {{
      background-color: #0f172a;
      color: #f8fafc;
      font-family: 'JetBrains Mono', monospace;
      font-size: 8pt;
      line-height: 1.45;
      padding: 12px 14px;
      border-radius: 6px;
      border-left: 4px solid #38bdf8;
      margin: 10px 0 14px 0;
      page-break-inside: avoid;
      box-shadow: 0 1px 3px rgba(0,0,0,0.1);
      white-space: pre-wrap !important;
      word-wrap: break-word !important;
      word-break: break-all !important;
      overflow-wrap: anywhere !important;
      overflow: visible !important;
    }}

    code {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 8.5pt;
      background-color: #f1f5f9;
      color: #0f172a;
      padding: 2px 5px;
      border-radius: 4px;
      border: 1px solid #e2e8f0;
      word-break: break-all;
      overflow-wrap: anywhere;
    }}

    pre code {{
      background-color: transparent;
      color: inherit;
      padding: 0;
      border: none;
      font-size: inherit;
      white-space: pre-wrap !important;
      word-break: break-all !important;
      overflow-wrap: anywhere !important;
    }}

    /* Semantic Alert Boxes */
    .alert {{
      padding: 12px 14px;
      border-radius: 6px;
      margin: 14px 0;
      font-size: 9pt;
      page-break-inside: avoid;
      border-left: 4px solid;
    }}

    .alert-warning {{
      background-color: #fffbeb;
      border-color: #f59e0b;
      color: #92400e;
    }}

    .alert-important {{
      background-color: #fef2f2;
      border-color: #ef4444;
      color: #991b1b;
    }}

    .alert-note {{
      background-color: #f0f9ff;
      border-color: #0284c7;
      color: #075985;
    }}

    .alert-caution {{
      background-color: #fef2f2;
      border-color: #dc2626;
      color: #7f1d1d;
    }}

    .alert-title {{
      font-weight: 700;
      margin-bottom: 4px;
      text-transform: uppercase;
      font-size: 8pt;
      letter-spacing: 0.05em;
    }}

    /* Tables */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 14px 0;
      font-size: 8.6pt;
      page-break-inside: avoid;
    }}

    th, td {{
      border: 1px solid #cbd5e1;
      padding: 8px 10px;
      text-align: left;
    }}

    th {{
      background-color: #1e293b;
      color: #ffffff;
      font-weight: 600;
    }}

    tr:nth-child(even) {{
      background-color: #f8fafc;
    }}

    /* ASCII Diagrams */
    .diagram-box {{
      background-color: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 10px 14px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 7.2pt;
      line-height: 1.35;
      color: #0f172a;
      margin: 12px 0;
      page-break-inside: avoid;
      white-space: pre;
      overflow: visible !important;
    }}

    .page-break {{
      page-break-before: always;
    }}

    /* Table of Contents */
    .toc {{
      background-color: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 18px 24px;
      margin-bottom: 20px;
      page-break-after: always;
      font-size: 9pt;
    }}

    .toc h2 {{
      margin-top: 0;
      font-size: 14pt;
      margin-bottom: 12px;
      padding-bottom: 6px;
      border-bottom: 2px solid #cbd5e1;
    }}

    .toc-list {{
      list-style: none;
      padding-left: 0;
      margin: 0;
    }}

    .toc-item {{
      margin-bottom: 6px;
      font-weight: 600;
      color: #1e3a8a;
    }}

    .toc-sublist {{
      list-style: none;
      padding-left: 18px;
      margin-top: 3px;
      margin-bottom: 6px;
    }}

    .toc-subitem {{
      font-weight: 400;
      color: #475569;
      margin-bottom: 2.5px;
      line-height: 1.4;
    }}

    .toc a {{
      color: inherit;
      text-decoration: none;
    }}

    @media print {{
      * {{
        overflow: visible !important;
        overflow-x: visible !important;
      }}
      ::-webkit-scrollbar {{
        display: none !important;
        width: 0 !important;
        height: 0 !important;
      }}
    }}
    """


# =============================================================================
# 1. TECHNICAL ANALYSIS & ARCHITECTURE SPECIFICATION (A4 Portrait)
# =============================================================================
TECHNICAL_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Technical Analysis and Architecture Specification</title>
  <style>{build_a4_css("Siemens Energy HackSTEM Challenge • Technical Analysis & Architecture")}</style>
</head>
<body>

  <!-- COVER PAGE -->
  <div class="cover">
    <div class="badge-k8s">Siemens Energy HackSTEM Series • Technical Report</div>
    <h1>Technical Analysis and <span>Architecture Specification</span></h1>
    <div class="subtitle">
      AI-Powered, Mobile-First Field Safety Assistant for Wind-Farm Operations with Multi-Horizon Weather Ingestion, Deterministic Safety Rules Engine, and Offline-First Resilience
    </div>

    <div class="cover-meta">
      <div class="meta-item">
        <div class="meta-label">Challenge &amp; Sponsor</div>
        <div class="meta-val">Siemens Energy HackSTEM AI Safety Challenge</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Weather Telemetry Source</div>
        <div class="meta-val">Siemens MyWeather&amp;Energy Multi-Horizon API</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Backend Architecture</div>
        <div class="meta-val">Python 3.10+ / FastAPI / Pydantic v2 / Hybrid AI</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Mobile Client Stack</div>
        <div class="meta-val">React Native 0.88 / Expo SDK 58 / TypeScript 6</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Safety Evaluation Engine</div>
        <div class="meta-val">Deterministic Sliding-Window + LLM Explainability</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Connectivity &amp; Localization</div>
        <div class="meta-val">Offline-First Local Cache • Trilingual (EN / ES / DE)</div>
      </div>
    </div>
  </div>

  <!-- TABLE OF CONTENTS -->
  <div class="toc">
    <h2>General Index</h2>
    <ul class="toc-list">
      <li class="toc-item"><a href="#sec-1">1. Executive Summary &amp; Operational Context</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#sec-1-1">1.1 Problem Statement in Wind-Farm Field Operations</a></li>
          <li class="toc-subitem"><a href="#sec-1-2">1.2 Architectural Objectives &amp; Pivotal Safety Question</a></li>
          <li class="toc-subitem"><a href="#sec-1-3">1.3 Critical Engineering Guardrails</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#sec-2">2. Section 1: Functional &amp; Non-Functional Requirements</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#sec-2-1">2.1 Key Stakeholder Roles (Site Technician &amp; Site Manager)</a></li>
          <li class="toc-subitem"><a href="#sec-2-2">2.2 Meteorological Ingestion Parameters (MyWeather&amp;Energy API)</a></li>
          <li class="toc-subitem"><a href="#sec-2-3">2.3 Non-Functional Requirements &amp; Service Level Targets</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#sec-3">3. Section 2: System Architecture &amp; Monorepo Topology</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#sec-3-1">3.1 Decoupled End-to-End Architecture Diagram</a></li>
          <li class="toc-subitem"><a href="#sec-3-2">3.2 Modular Monorepo Structure</a></li>
          <li class="toc-subitem"><a href="#sec-3-3">3.3 Data Ingestion &amp; Normalization Pipeline</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#sec-4">4. Section 3: Deterministic Safety Rules Engine &amp; Hybrid AI</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#sec-4-1">4.1 Activity-Specific Safety Threshold Matrix</a></li>
          <li class="toc-subitem"><a href="#sec-4-2">4.2 Contiguous Sliding-Window Evaluation Algorithm</a></li>
          <li class="toc-subitem"><a href="#sec-4-3">4.3 Hybrid AI Safety Advisor &amp; What-If Schedule Explorer</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#sec-5">5. Section 4: REST API Contracts, Mobile Client &amp; Offline Sync</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#sec-5-1">5.1 FastAPI Endpoint Specification &amp; JSON Payloads</a></li>
          <li class="toc-subitem"><a href="#sec-5-2">5.2 Offline-First Caching &amp; On-Device Fallback Evaluator</a></li>
          <li class="toc-subitem"><a href="#sec-5-3">5.3 Containerized Deployment &amp; Verification Suite</a></li>
        </ul>
      </li>
    </ul>
  </div>

  <!-- 1. EXECUTIVE SUMMARY -->
  <h2 id="sec-1">1. Executive Summary &amp; Operational Context</h2>
  <p>
    In renewable energy infrastructure, field technicians and wind-farm site managers operate in hazardous, geographically isolated environments. Severe meteorological events—such as lightning strikes, high wind gusts, heavy precipitation, high humidity during composite curing, and extreme temperature fluctuations—pose immediate threats to human life and risk catastrophic damage to multi-million-euro turbine assets.
  </p>
  <p>
    This technical report details the architecture, mathematical threshold algorithms, data contracts, and offline synchronization design of the <strong>AI-Powered Field Safety Assistant</strong> built for the <strong>Siemens Energy HackSTEM Challenge</strong>.
  </p>

  <h3 id="sec-1-1">1.1 Problem Statement in Wind-Farm Field Operations</h3>
  <p>
    Standard meteorological portals provide raw forecast charts (wind curves, pressure maps, rain percentages) that require manual interpretation by technicians wearing heavy Personal Protective Equipment (PPE) at the base of a turbine. Interpreting whether a 3-hour blade repair or a 4-hour crane lift can complete safely before a lightning front arrives introduces cognitive load and human error.
  </p>

  <h3 id="sec-1-2">1.2 Architectural Objectives &amp; Pivotal Safety Question</h3>
  <p>
    The entire system architecture is engineered to answer one fundamental operational question with deterministic precision and natural-language clarity:
  </p>
  <div class="alert alert-note">
    <div class="alert-title">Core Operational Mandate</div>
    <strong>"Can I safely perform this task, at this place, at this time?"</strong> — And if not, when is the next contiguous safe working window?
  </div>

  <h3 id="sec-1-3">1.3 Critical Engineering Guardrails</h3>
  <div class="alert alert-important">
    <div class="alert-title">Guardrail 1: Zero AI Hallucination on Life-Safety Thresholds</div>
    Go / No-Go / Delay determinations are computed exclusively by a deterministic Python/TypeScript rules engine against strict numeric thresholds. The AI reasoning layer never overrides a threshold violation; it translates deterministic violations and forecast trends into actionable field briefings.
  </div>
  <div class="alert alert-warning">
    <div class="alert-title">Guardrail 2: Contiguous Working Window Enforcement</div>
    A task requiring 5 continuous hours (e.g., Blade Replacement) must satisfy every meteorological threshold for 5 consecutive hourly slots. Isolated 1-hour calm intervals are rejected to prevent stranding technicians mid-operation.
  </div>

  <!-- SECTION 1: REQUIREMENTS -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="sec-2">2. Section 1: Functional &amp; Non-Functional Requirements</h2>
    <p>Engineering synthesis of stakeholder roles, meteorological telemetry variables, and field resilience targets.</p>
  </div>

  <h3 id="sec-2-1">2.1 Key Stakeholder Roles (Site Technician &amp; Site Manager)</h3>
  <table>
    <thead>
      <tr>
        <th>Stakeholder Role</th>
        <th>Operational Scope</th>
        <th>Primary System Capabilities Required</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Site Technician</strong></td>
        <td>Hands-on turbine execution: Blade Delamination Repair, Blade Replacement, Tower &amp; Nacelle Inspection.</td>
        <td>Instant <code>GO</code> / <code>DELAY</code> / <code>NO-GO</code> badge, exact contiguous safe window timestamps, triggering hazard alerts, and full offline functionality.</td>
      </tr>
      <tr>
        <td><strong>Site Manager</strong></td>
        <td>Park-wide coordination: Crane Operation, Major Corrective Maintenance, Site Access Authorization.</td>
        <td>Multi-horizon risk visibility, <em>What-If</em> schedule offset simulator (<code>+3h</code>, <code>+6h</code>, <code>+12h</code>), and prevent abortive crane mobilizations.</td>
      </tr>
    </tbody>
  </table>

  <h3 id="sec-2-2">2.2 Meteorological Ingestion Parameters (MyWeather&amp;Energy API)</h3>
  <p>
    The backend ingestion service normalizes multi-horizon hourly forecast payloads from the <strong>Siemens MyWeather&amp;Energy API</strong> into strongly typed Pydantic v2 models:
  </p>
  <ul>
    <li><strong>Mean Wind Speed (<code>wind_speed_ms</code>):</strong> Sustained wind velocity in <code>m/s</code> measured at hub/working elevation.</li>
    <li><strong>Wind Gusts (<code>wind_gust_ms</code>):</strong> Peak transient wind gust velocity in <code>m/s</code> critical for crane stability and suspended loads.</li>
    <li><strong>Lightning Probability (<code>lightning_prob_pct</code>):</strong> Percentage probability (<code>0% - 100%</code>) of electrical storm activity.</li>
    <li><strong>Precipitation Rate (<code>precipitation_mm_h</code>):</strong> Rainfall/icing intensity in <code>mm/h</code> affecting composite resin curing and slip hazards.</li>
    <li><strong>Air Temperature (<code>temperature_c</code>):</strong> Ambient temperature in <code>°C</code> at <code>2 m</code> / nacelle height (enforcing <code>min_temp_c</code> and <code>max_temp_c</code> bounds).</li>
    <li><strong>Relative Humidity (<code>humidity_pct</code>):</strong> Atmospheric moisture percentage (<code>0% - 100%</code>), critical for epoxy/fiberglass delamination repairs.</li>
  </ul>

  <h3 id="sec-2-3">2.3 Non-Functional Requirements &amp; Service Level Targets</h3>
  <table>
    <thead>
      <tr>
        <th>Dimension</th>
        <th>Target Metric</th>
        <th>Architectural Implementation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Evaluation Latency</strong></td>
        <td><code>&lt; 50 ms</code> (Local) / <code>&lt; 200 ms</code> (API)</td>
        <td>Vector-free O(N) sliding window over 48-hour forecast arrays.</td>
      </tr>
      <tr>
        <td><strong>Offline Availability</strong></td>
        <td><code>100%</code> core evaluation offline</td>
        <td>Local forecast cache + isomorphic TypeScript fallback evaluator on mobile.</td>
      </tr>
      <tr>
        <td><strong>LLM Cost Control</strong></td>
        <td><code>&gt; 90%</code> token reduction</td>
        <td>Deterministic rules run first; structured narrative synthesis runs only on demand.</td>
      </tr>
      <tr>
        <td><strong>Localization (i18n)</strong></td>
        <td>3 Languages (<code>EN</code>, <code>ES</code>, <code>DE</code>)</td>
        <td>Default English UI with instant runtime switching to Spanish and German.</td>
      </tr>
    </tbody>
  </table>

  <!-- SECTION 2: SYSTEM ARCHITECTURE -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="sec-3">3. Section 2: System Architecture &amp; Monorepo Topology</h2>
    <p>Decoupled client-server topology with offline-first state synchronization and Docs-as-Code automation.</p>
  </div>

  <h3 id="sec-3-1">3.1 Decoupled End-to-End Architecture Diagram</h3>
  <div class="diagram-box">+-----------------------------------------------------------------------------------+
|                        HACKSTEM AI FIELD SAFETY ARCHITECTURE                      |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  +-----------------------------------+      +----------------------------------+  |
|  | Siemens Energy                    |      | AI Reasoning &amp; Explainer Layer   |  |
|  | MyWeather&amp;Energy Forecast API     |      | (Contextual Briefing &amp; What-If)  |  |
|  +-----------------+-----------------+      +----------------+-----------------+  |
|                    | Multi-Horizon JSON                      |                    |
|                    v                                         v                    |
|  +-----------------------------------------------------------+-----------------+  |
|  |                     FastAPI Backend Service (Python 3.10+)                  |  |
|  |  - Weather Ingestion &amp; Pydantic v2 Normalization (weather_client.py)        |  |
|  |  - Deterministic Safety Rules Engine (safety_evaluator.py)                  |  |
|  |  - Contiguous Sliding-Window Calculator (GO / DELAY / NO-GO)                |  |
|  |  - What-If Schedule Offset Simulator (+3h, +6h, +12h comparisons)           |  |
|  +-------------------------------------+---------------------------------------+  |
|                                        | REST / JSON (/api/v1/*)                  |
|                                        v                                          |
|  +-----------------------------------------------------------------------------+  |
|  |                 React Native (Expo SDK 58) Mobile Client                    |  |
|  |  - Role-Based Viewport (Site Technician vs. Site Manager)                   |  |
|  |  - High-Contrast Decision Banner + Triggering Hazard Breakdown              |  |
|  |  - Offline-First Cache (forecastCache.ts) + Local Fallback Rules Engine     |  |
|  |  - Multi-Language i18n Engine (English Default, Spanish, German)            |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+</div>

  <h3 id="sec-3-2">3.2 Modular Monorepo Structure</h3>
  <pre><code>my-hackstem/
├── docs/                                # Docs-as-Code: Editorial HTML5 + PDF deliverables
│   ├── technical/                       # Technical Analysis &amp; Architecture (.md, .html, .pdf)
│   ├── functional/                      # Functional Analysis &amp; User Manual (.md, .html, .pdf)
│   └── presentation/                    # Pitch Presentation Slides 16:9 (.md, .html, .pdf)
├── scripts/
│   ├── generate_html_pdf.py             # Zero-LaTeX HTML5/CSS3 + Headless Chrome + pypdf compiler
│   └── build-docs.sh                    # Automated CLI documentation build entrypoint
├── src/
│   ├── backend/                         # Python FastAPI backend service
│   │   ├── app/
│   │   │   ├── main.py                  # FastAPI routes (/health, /api/v1/tasks, /weather, /safety)
│   │   │   ├── models/domain.py         # Pydantic v2 schemas &amp; threshold data contracts
│   │   │   └── services/                # weather_client.py, safety_evaluator.py, llm_explainer.py
│   │   └── tests/                       # Pytest unit &amp; API integration test suite
│   └── mobile/                          # React Native (Expo SDK 58) mobile application
│       ├── App.tsx                      # Main interactive mobile UI with offline &amp; What-If views
│       └── src/                         # i18n (EN/ES/DE), offline cache, and local fallback engine
├── deploy/                              # Docker &amp; Docker Compose configuration
└── openspec/                            # OpenSpec specifications and change history</code></pre>

  <h3 id="sec-3-3">3.3 Data Ingestion &amp; Normalization Pipeline</h3>
  <p>
    The module <code>src/backend/app/services/weather_client.py</code> abstracts external API calls behind a deterministic normalization contract. Every hourly datapoint is validated for unit consistency (converting knots or <code>km/h</code> to <code>m/s</code> when needed, clamping probability ranges to <code>0..100%</code>) and paired with an offline fixture generator simulating realistic wind-park weather fronts (morning storm clearing into an afternoon safe window).
  </p>

  <!-- SECTION 3: RULES ENGINE & HYBRID AI -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="sec-4">4. Section 3: Deterministic Safety Rules Engine &amp; Hybrid AI</h2>
    <p>Threshold profiles, contiguous window evaluation algorithm, and natural-language risk explainability.</p>
  </div>

  <h3 id="sec-4-1">4.1 Activity-Specific Safety Threshold Matrix</h3>
  <p>
    Each operational task defines strict meteorological upper and lower bounds in <code>src/backend/app/services/safety_evaluator.py</code>:
  </p>
  <table>
    <thead>
      <tr>
        <th>Task ID &amp; Name</th>
        <th>Role</th>
        <th>Min Window</th>
        <th>Max Wind</th>
        <th>Max Gust</th>
        <th>Max Lightning</th>
        <th>Max Precip</th>
        <th>Temp / Humidity</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Blade Delamination Repair</strong><br><code>blade_repair</code></td>
        <td>Technician</td>
        <td><code>3 h</code></td>
        <td><code>10.0 m/s</code></td>
        <td><code>12.0 m/s</code></td>
        <td><code>5.0%</code></td>
        <td><code>1.0 mm/h</code></td>
        <td><code>5°C .. 35°C</code><br><code>&lt;= 85% RH</code></td>
      </tr>
      <tr>
        <td><strong>Blade Replacement</strong><br><code>blade_replacement</code></td>
        <td>Technician</td>
        <td><code>5 h</code></td>
        <td><code>8.0 m/s</code></td>
        <td><code>10.0 m/s</code></td>
        <td><code>2.0%</code></td>
        <td><code>0.0 mm/h</code></td>
        <td><code>0°C .. 35°C</code><br><code>&lt;= 95% RH</code></td>
      </tr>
      <tr>
        <td><strong>Tower / Nacelle Inspection</strong><br><code>tower_inspection</code></td>
        <td>Technician</td>
        <td><code>2 h</code></td>
        <td><code>12.0 m/s</code></td>
        <td><code>15.0 m/s</code></td>
        <td><code>5.0%</code></td>
        <td><code>2.0 mm/h</code></td>
        <td><code>-5°C .. 38°C</code><br><code>&lt;= 95% RH</code></td>
      </tr>
      <tr>
        <td><strong>Crane Operation</strong><br><code>crane_operation</code></td>
        <td>Manager</td>
        <td><code>4 h</code></td>
        <td><code>9.0 m/s</code></td>
        <td><code>11.0 m/s</code></td>
        <td><code>1.0%</code></td>
        <td><code>0.5 mm/h</code></td>
        <td><code>-5°C .. 35°C</code><br><code>&lt;= 95% RH</code></td>
      </tr>
      <tr>
        <td><strong>Major Corrective Maint.</strong><br><code>major_maintenance</code></td>
        <td>Manager</td>
        <td><code>5 h</code></td>
        <td><code>10.0 m/s</code></td>
        <td><code>12.0 m/s</code></td>
        <td><code>3.0%</code></td>
        <td><code>1.0 mm/h</code></td>
        <td><code>-5°C .. 35°C</code><br><code>&lt;= 95% RH</code></td>
      </tr>
      <tr>
        <td><strong>Site Access Authorization</strong><br><code>site_access</code></td>
        <td>Manager</td>
        <td><code>1 h</code></td>
        <td><code>15.0 m/s</code></td>
        <td><code>18.0 m/s</code></td>
        <td><code>10.0%</code></td>
        <td><code>5.0 mm/h</code></td>
        <td><code>-10°C .. 40°C</code><br><code>&lt;= 100% RH</code></td>
      </tr>
    </tbody>
  </table>

  <h3 id="sec-4-2">4.2 Contiguous Sliding-Window Evaluation Algorithm</h3>
  <p>
    Given a forecast series <code>F = [p_0, p_1, ..., p_n]</code> starting at the requested evaluation index <code>s</code> and a task requiring <code>D = min_duration_hours</code>:
  </p>
  <pre><code>def evaluate_task_safety(task_id: str, forecast: List[WeatherForecastPoint], start_index: int = 0):
    task = TASK_PROFILES[task_id]
    required_slots = task.min_duration_hours
    active_points = forecast[start_index:]

    # 1. Check each hourly slot for threshold violations
    slot_violations = [check_point_violations(pt, task) for pt in active_points]

    # 2. Scan for all contiguous safe windows of length >= required_slots
    safe_windows = find_contiguous_safe_windows(active_points, slot_violations, required_slots)

    # 3. Classify Decision:
    # - GO:    First safe window starts immediately at active_points[0]
    # - DELAY: Immediate slot has violations, but a valid safe window exists later in horizon
    # - NO-GO: Zero contiguous windows of length >= required_slots exist in the forecast horizon</code></pre>

  <h3 id="sec-4-3">4.3 Hybrid AI Safety Advisor &amp; What-If Schedule Explorer</h3>
  <p>
    The service <code>src/backend/app/services/llm_explainer.py</code> receives the deterministic output (<code>SafetyDecision</code>, active violations, and discovered <code>SafeWindow</code> array) and generates a human-centered briefing:
  </p>
  <ul>
    <li><strong>Contextual Risk Explanation:</strong> Explains which specific parameters failed at the current timestamp and by how much (e.g., <em>"Wind speed 12.0 m/s exceeds 10.0 m/s limit; Lightning probability 25.0% exceeds 5.0% limit"</em>).</li>
    <li><strong>Proactive Rescheduling Advice:</strong> Points the crew directly to the next contiguous safe window (e.g., <em>"Recommended safe working window: 12:00 UTC to 17:00 UTC (5h continuous)"</em>).</li>
    <li><strong>What-If Schedule Simulator:</strong> Evaluates multiple candidate time offsets (<code>+3h</code>, <code>+6h</code>, <code>+12h</code>) in a single request, ranking alternative shifts by decision status and violation count.</li>
  </ul>

  <!-- SECTION 4: API, OFFLINE & DEPLOYMENT -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="sec-5">5. Section 4: REST API Contracts, Mobile Client &amp; Offline Sync</h2>
    <p>FastAPI endpoint specifications, offline resilience architecture, and containerized verification.</p>
  </div>

  <h3 id="sec-5-1">5.1 FastAPI Endpoint Specification &amp; JSON Payloads</h3>
  <pre><code># 1. Evaluate Safety for a Specific Operational Task
POST /api/v1/safety/evaluate
Content-Type: application/json
{{
  "task_id": "blade_repair",
  "location": "Hardegsen Wind Park, DE",
  "start_hour_offset": 0
}}

# Response (200 OK):
{{
  "task_id": "blade_repair",
  "task_name": "Blade Delamination Repair",
  "role": "technician",
  "decision": "DELAY",
  "required_duration_hours": 3,
  "recommended_window": {{
    "start_time": "2026-12-03T12:00:00Z",
    "end_time": "2026-12-03T17:00:00Z",
    "duration_hours": 5
  }},
  "triggering_violations": [
    "Wind speed 12.0 m/s exceeds 10.0 m/s limit",
    "Lightning probability 25.0% exceeds 5.0% limit",
    "Humidity 88.0% exceeds 85.0% limit"
  ],
  "ai_explanation": "DELAY advised for Blade Delamination Repair at Hardegsen Wind Park, DE. Current conditions violate safety limits. Postpone execution until the next verified 5h safe window from 2026-12-03T12:00:00Z to 2026-12-03T17:00:00Z."
}}</code></pre>

  <h3 id="sec-5-2">5.2 Offline-First Caching &amp; On-Device Fallback Evaluator</h3>
  <p>
    Wind turbine technicians frequently lose cellular connectivity inside steel towers or offshore bases. The mobile client (<code>src/mobile/src/storage/forecastCache.ts</code>) implements a two-tier resilience pattern:
  </p>
  <ol>
    <li><strong>Proactive Forecast Caching:</strong> Whenever the app fetches a forecast from FastAPI, it persists the normalized 24h/48h telemetry array and UTC synchronization timestamp locally.</li>
    <li><strong>Isomorphic On-Device Evaluation:</strong> When offline (or when the user toggles <em>Simulate Offline</em>), the mobile app loads the cached forecast and executes the local TypeScript rules engine, delivering identical <code>GO / DELAY / NO-GO</code> and <em>What-If</em> results with an explicit <code>OFFLINE MODE</code> status banner.</li>
  </ol>

  <h3 id="sec-5-3">5.3 Containerized Deployment &amp; Verification Suite</h3>
  <pre><code># Run Backend Unit &amp; API Integration Tests (Pytest)
cd src/backend &amp;&amp; .venv/bin/pytest -v

# Launch Containerized Backend via Docker Compose
docker compose -f deploy/docker-compose.yml up --build -d

# Compile All Editorial HTML5 &amp; PDF Deliverables (Zero-LaTeX Pipeline)
bash scripts/build-docs.sh</code></pre>

</body>
</html>
"""

TECHNICAL_OUTLINE = [
    {"title": "Cover Page", "page": 0},
    {"title": "General Index", "page": 1},
    {
        "title": "1. Executive Summary & Operational Context",
        "id": "sec-1",
        "children": [
            {"title": "1.1 Problem Statement in Wind-Farm Field Operations", "id": "sec-1-1"},
            {"title": "1.2 Architectural Objectives & Pivotal Safety Question", "id": "sec-1-2"},
            {"title": "1.3 Critical Engineering Guardrails", "id": "sec-1-3"},
        ],
    },
    {
        "title": "2. Section 1: Functional & Non-Functional Requirements",
        "id": "sec-2",
        "children": [
            {"title": "2.1 Key Stakeholder Roles (Site Technician & Site Manager)", "id": "sec-2-1"},
            {"title": "2.2 Meteorological Ingestion Parameters (MyWeather&Energy API)", "id": "sec-2-2"},
            {"title": "2.3 Non-Functional Requirements & Service Level Targets", "id": "sec-2-3"},
        ],
    },
    {
        "title": "3. Section 2: System Architecture & Monorepo Topology",
        "id": "sec-3",
        "children": [
            {"title": "3.1 Decoupled End-to-End Architecture Diagram", "id": "sec-3-1"},
            {"title": "3.2 Modular Monorepo Structure", "id": "sec-3-2"},
            {"title": "3.3 Data Ingestion & Normalization Pipeline", "id": "sec-3-3"},
        ],
    },
    {
        "title": "4. Section 3: Deterministic Safety Rules Engine & Hybrid AI",
        "id": "sec-4",
        "children": [
            {"title": "4.1 Activity-Specific Safety Threshold Matrix", "id": "sec-4-1"},
            {"title": "4.2 Contiguous Sliding-Window Evaluation Algorithm", "id": "sec-4-2"},
            {"title": "4.3 Hybrid AI Safety Advisor & What-If Schedule Explorer", "id": "sec-4-3"},
        ],
    },
    {
        "title": "5. Section 4: REST API Contracts, Mobile Client & Offline Sync",
        "id": "sec-5",
        "children": [
            {"title": "5.1 FastAPI Endpoint Specification & JSON Payloads", "id": "sec-5-1"},
            {"title": "5.2 Offline-First Caching & On-Device Fallback Evaluator", "id": "sec-5-2"},
            {"title": "5.3 Containerized Deployment & Verification Suite", "id": "sec-5-3"},
        ],
    },
]


# =============================================================================
# 2. FUNCTIONAL ANALYSIS & USER GUIDE (A4 Portrait)
# =============================================================================
FUNCTIONAL_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Functional Analysis &amp; User Guide</title>
  <style>{build_a4_css("Siemens Energy HackSTEM Challenge • Functional Analysis & User Guide")}</style>
</head>
<body>

  <!-- COVER PAGE -->
  <div class="cover">
    <div class="badge-k8s">Siemens Energy HackSTEM Series • Operational Manual</div>
    <h1>Functional Analysis &amp; <span>Field User Guide</span></h1>
    <div class="subtitle">
      Standard Operating Procedures, Persona Workflows, Role-Based Maintenance Scenarios, and Mobile Screen Guide for Wind-Farm Field Safety Operations
    </div>

    <div class="cover-meta">
      <div class="meta-item">
        <div class="meta-label">Target User Personas</div>
        <div class="meta-val">Site Technicians ("Alex") &amp; Site Managers ("Elena")</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Operational Scenarios Covered</div>
        <div class="meta-val">6 Standard Wind-Turbine Maintenance &amp; Crane Tasks</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Decision Output States</div>
        <div class="meta-val">GO (Emerald) • DELAY (Amber) • NO-GO (Crimson)</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Planning &amp; Rescheduling</div>
        <div class="meta-val">AI Risk Briefing &amp; What-If Offset Explorer (+3h/+6h/+12h)</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Field Connectivity Mode</div>
        <div class="meta-val">Automatic Offline Cache Fallback with Timestamp Banner</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Supported UI Languages</div>
        <div class="meta-val">English (EN Default) • Español (ES) • Deutsch (DE)</div>
      </div>
    </div>
  </div>

  <!-- TABLE OF CONTENTS -->
  <div class="toc">
    <h2>General Index</h2>
    <ul class="toc-list">
      <li class="toc-item"><a href="#fsec-1">1. Introduction &amp; Operational Purpose</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#fsec-1-1">1.1 Mission-Critical Field Decision Support</a></li>
          <li class="toc-subitem"><a href="#fsec-1-2">1.2 User Personas &amp; Field Responsibilities</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#fsec-2">2. Section 1: Operational Tasks &amp; Safety Decision States</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#fsec-2-1">2.1 Six Standard Siemens Energy Maintenance Scenarios</a></li>
          <li class="toc-subitem"><a href="#fsec-2-2">2.2 Operational Decision States: GO, DELAY, and NO-GO</a></li>
          <li class="toc-subitem"><a href="#fsec-2-3">2.3 Field Safety Alerts &amp; Compliance Rules</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#fsec-3">3. Section 2: Mobile Application Screens &amp; User Experience</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#fsec-3-1">3.1 Screen 1: Park Header, Connectivity Badge &amp; Language Switcher</a></li>
          <li class="toc-subitem"><a href="#fsec-3-2">3.2 Screen 2: Role Switcher &amp; Task Selection Deck</a></li>
          <li class="toc-subitem"><a href="#fsec-3-3">3.3 Screen 3: Safety Decision Banner, Hazards &amp; AI Briefing</a></li>
          <li class="toc-subitem"><a href="#fsec-3-4">3.4 Screen 4: Interactive "What-If" Schedule Explorer</a></li>
          <li class="toc-subitem"><a href="#fsec-3-5">3.5 Screen 5: Offline Mode &amp; Cached Forecast Banner</a></li>
        </ul>
      </li>
      <li class="toc-item"><a href="#fsec-4">4. Section 3: Standard Operating Procedure (Step-by-Step Workflow)</a>
        <ul class="toc-sublist">
          <li class="toc-subitem"><a href="#fsec-4-1">4.1 Pre-Climb Workflow for Site Technicians</a></li>
          <li class="toc-subitem"><a href="#fsec-4-2">4.2 Crane Dispatch &amp; What-If Workflow for Site Managers</a></li>
          <li class="toc-subitem"><a href="#fsec-4-3">4.3 Troubleshooting &amp; Field FAQ</a></li>
        </ul>
      </li>
    </ul>
  </div>

  <!-- 1. INTRODUCTION & PERSONAS -->
  <h2 id="fsec-1">1. Introduction &amp; Operational Purpose</h2>
  <p>
    This functional manual defines the operational workflows, user personas, task profiles, and screen-by-screen user guide for the <strong>AI-Powered Field Safety Assistant</strong>. The application empowers onshore and offshore wind-farm personnel to turn complex multi-horizon weather telemetry into immediate, unambiguous safety decisions.
  </p>

  <h3 id="fsec-1-1">1.1 Mission-Critical Field Decision Support</h3>
  <div class="alert alert-note">
    <div class="alert-title">The Field Technician's Question</div>
    Before ascending a 100-meter turbine tower or authorizing a heavy crane lift, every operator must verify: <strong>"Can I safely perform this task, at this place, at this time?"</strong>
  </div>

  <h3 id="fsec-1-2">1.2 User Personas &amp; Field Responsibilities</h3>
  <table>
    <thead>
      <tr>
        <th>Persona</th>
        <th>Role &amp; Environment</th>
        <th>Operational Pain Points Solved</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Site Technician ("Alex")</strong></td>
        <td>Field specialist performing blade repairs, composite curing, and tower/nacelle inspections at height.</td>
        <td>Eliminates manual chart reading on small screens under sunlight glare; guarantees a contiguous safe window before starting multi-hour tasks.</td>
      </tr>
      <tr>
        <td><strong>Site Manager ("Elena")</strong></td>
        <td>Wind park coordinator managing crane dispatch, major overhauls, and multi-crew site access permits.</td>
        <td>Prevents expensive abortive crane mobilizations by comparing <code>+3h</code>, <code>+6h</code>, and <code>+12h</code> schedule alternatives via the What-If Explorer.</td>
      </tr>
    </tbody>
  </table>

  <!-- SECTION 1: OPERATIONAL TASKS -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="fsec-2">2. Section 1: Operational Tasks &amp; Safety Decision States</h2>
    <p>Detailed breakdown of the 6 standard maintenance scenarios and their deterministic decision outputs.</p>
  </div>

  <h3 id="fsec-2-1">2.1 Six Standard Siemens Energy Maintenance Scenarios</h3>
  <div class="diagram-box">+-----------------------------------------------------------------------------------+
|                     OPERATIONAL MAINTENANCE TASKS BREAKDOWN                       |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  SITE TECHNICIAN SCENARIOS:                                                       |
|  [1] Blade Delamination Repair (3h Continuous Window)                             |
|      - Critical Limits: Wind &lt;= 10 m/s | Gusts &lt;= 12 m/s | Humidity &lt;= 85%        |
|      - Lightning &lt; 5% | Precipitation &lt; 1.0 mm/h | Temp: 5°C to 35°C              |
|                                                                                   |
|  [2] Blade Replacement (5h Continuous Window)                                     |
|      - Critical Limits: Wind &lt;= 8 m/s  | Gusts &lt;= 10 m/s | Precipitation: 0 mm/h  |
|      - Lightning &lt; 2% | High crane &amp; rotor alignment sensitivity                  |
|                                                                                   |
|  [3] Tower / Nacelle Inspection (2h Continuous Window)                            |
|      - Critical Limits: Wind &lt;= 12 m/s | Gusts &lt;= 15 m/s | Lightning &lt; 5%         |
|      - Precipitation &lt; 2.0 mm/h | Internal/external climb safety                  |
|                                                                                   |
|  SITE MANAGER SCENARIOS:                                                          |
|  [4] Crane Operation (4h Continuous Window)                                       |
|      - Critical Limits: Wind &lt;= 9 m/s  | Gusts &lt;= 11 m/s | Lightning &lt; 1%         |
|      - Precipitation &lt; 0.5 mm/h | Zero tolerance for electrical storm risk        |
|                                                                                   |
|  [5] Major Corrective Maintenance (5h Continuous Window)                          |
|      - Critical Limits: Wind &lt;= 10 m/s | Gusts &lt;= 12 m/s | Lightning &lt; 3%         |
|      - Precipitation &lt; 1.0 mm/h | Extended multi-crew nacelle open-hatch work     |
|                                                                                   |
|  [6] Site Access Authorization (1h+ Working Period Window)                        |
|      - Critical Limits: Wind &lt;= 15 m/s | Gusts &lt;= 18 m/s | Lightning &lt; 10%        |
|      - Precipitation &lt; 5.0 mm/h | Park road &amp; perimeter access control            |
+-----------------------------------------------------------------------------------+</div>

  <h3 id="fsec-2-2">2.2 Operational Decision States: GO, DELAY, and NO-GO</h3>
  <table>
    <thead>
      <tr>
        <th>Decision Badge</th>
        <th>Color Code</th>
        <th>Condition Triggered</th>
        <th>Mandatory Field Protocol</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong><code>[GO]</code></strong></td>
        <td>Emerald Green (<code>#16a34a</code>)</td>
        <td>Current timestamp and at least <code>N</code> contiguous hours satisfy all task thresholds.</td>
        <td>Authorize work permit. Confirm crew completion before the displayed safe window end time.</td>
      </tr>
      <tr>
        <td><strong><code>[DELAY]</code></strong></td>
        <td>Amber Warning (<code>#d97706</code>)</td>
        <td>Current hour violates one or more limits, but a valid contiguous window opens later today.</td>
        <td>Hold climb/dispatch. Stage equipment and schedule execution for the recommended start time.</td>
      </tr>
      <tr>
        <td><strong><code>[NO-GO]</code></strong></td>
        <td>Crimson Red (<code>#dc2626</code>)</td>
        <td>Severe weather prevents any contiguous safe window of required duration across the horizon.</td>
        <td>Suspend operation. Open the What-If Explorer to evaluate alternative shifts or days.</td>
      </tr>
    </tbody>
  </table>

  <h3 id="fsec-2-3">2.3 Field Safety Alerts &amp; Compliance Rules</h3>
  <div class="alert alert-caution">
    <div class="alert-title">Mandatory Rule: Lightning &amp; Gust Overrides</div>
    If real-time lightning strikes are detected within 30 km or gusts exceed the task threshold during execution, technicians must abort and descend immediately regardless of earlier forecast windows.
  </div>

  <!-- SECTION 2: APPLICATION SCREENS -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="fsec-3">3. Section 2: Mobile Application Screens &amp; User Experience</h2>
    <p>Visual walkthrough of the mobile interface designed for high-glare, gloved field operation.</p>
  </div>

  <h3 id="fsec-3-1">3.1 Screen 1: Park Header, Connectivity Badge &amp; Language Switcher</h3>
  <ul>
    <li><strong>Wind Park Header:</strong> Displays the active site (<code>Hardegsen Wind Park, DE (51.65°N, 9.83°E)</code>).</li>
    <li><strong>Connectivity Status Badge:</strong> Live indicator showing <code>ONLINE</code> (green pill) when connected to the FastAPI backend, or <code>OFFLINE</code> (amber pill) when operating on cached telemetry.</li>
    <li><strong>Language Selector:</strong> One-tap buttons for <code>EN</code> (English), <code>ES</code> (Spanish), and <code>DE</code> (German).</li>
  </ul>

  <h3 id="fsec-3-2">3.2 Screen 2: Role Switcher &amp; Task Selection Deck</h3>
  <ul>
    <li><strong>Role Switcher:</strong> Segmented toggle switching the workspace between <strong>Site Technician</strong> and <strong>Site Manager</strong>.</li>
    <li><strong>Task Cards:</strong> Displays the tasks assigned to the active role along with each task's minimum continuous duration badge (<code>3h</code>, <code>5h</code>, <code>2h</code>, <code>4h</code>, <code>1h</code>).</li>
  </ul>

  <h3 id="fsec-3-3">3.3 Screen 3: Safety Decision Banner, Hazards &amp; AI Briefing</h3>
  <pre><code>+-----------------------------------------------------------------------+
|  DECISION: [ DELAY ]                        Required Window: 3h       |
|  Recommended Safe Window: 12:00 UTC -> 17:00 UTC (5h contiguous)      |
+-----------------------------------------------------------------------+
|  TRIGGERING HAZARDS AT CURRENT HOUR (08:00 UTC):                      |
|   * Wind speed 12.0 m/s exceeds 10.0 m/s limit                        |
|   * Lightning probability 25.0% exceeds 5.0% limit                    |
|   * Humidity 88.0% exceeds 85.0% limit                                |
+-----------------------------------------------------------------------+
|  AI SAFETY BRIEFING:                                                  |
|  "DELAY advised for Blade Delamination Repair at Hardegsen Wind Park. |
|   Morning storm front violates wind, lightning, and humidity limits.  |
|   Wait for the verified 5-hour safe window opening at 12:00 UTC."     |
+-----------------------------------------------------------------------+</code></pre>

  <h3 id="fsec-3-4">3.4 Screen 4: Interactive "What-If" Schedule Explorer</h3>
  <p>
    Located directly below the AI Safety Briefing, the <strong>What-If Schedule Explorer</strong> enables one-tap simulation of alternative start times (<code>+3h</code>, <code>+6h</code>, <code>+12h</code>):
  </p>
  <ul>
    <li><strong><code>+3h Offset (11:00 UTC)</code>:</strong> Shows <code>DELAY</code> (1 violation remaining as storm clears).</li>
    <li><strong><code>+6h Offset (14:00 UTC)</code>:</strong> Transitions to <code>GO</code> (0 violations; inside the 12:00–17:00 UTC calm window).</li>
    <li><strong><code>+12h Offset (20:00 UTC)</code>:</strong> Evaluates evening wind pickup for night-shift feasibility.</li>
  </ul>

  <h3 id="fsec-3-5">3.5 Screen 5: Offline Mode &amp; Cached Forecast Banner</h3>
  <div class="alert alert-warning">
    <div class="alert-title">Offline Mode Active Banner</div>
    When network connectivity is lost, the app displays: <code>OFFLINE MODE — Evaluating safety rules locally using cached forecast (Last Sync: UTC Timestamp)</code>. All task switching and What-If calculations continue uninterrupted.
  </div>

  <!-- SECTION 3: SOP WORKFLOWS -->
  <div class="page-break"></div>
  <div class="section-banner">
    <h2 id="fsec-4">4. Section 3: Standard Operating Procedure (Step-by-Step Workflow)</h2>
    <p>Field execution checklists for technicians and site managers.</p>
  </div>

  <h3 id="fsec-4-1">4.1 Pre-Climb Workflow for Site Technicians</h3>
  <ol>
    <li>Launch the <strong>HackSTEM Field Safety Assistant</strong> on the mobile device at the base of the turbine.</li>
    <li>Confirm the active role is set to <strong>Site Technician</strong> and select the assigned maintenance task (e.g., <em>Blade Delamination Repair</em>).</li>
    <li>Inspect the <strong>Decision Banner</strong>:
      <ul>
        <li>If <strong><code>GO</code></strong>: Record the safe window end time on the work permit and begin ascent.</li>
        <li>If <strong><code>DELAY</code></strong>: Note the triggering hazards and wait until the recommended safe window start time.</li>
        <li>If <strong><code>NO-GO</code></strong>: Do not climb; notify the Site Manager.</li>
      </ul>
    </li>
  </ol>

  <h3 id="fsec-4-2">4.2 Crane Dispatch &amp; What-If Workflow for Site Managers</h3>
  <ol>
    <li>Switch the role selector to <strong>Site Manager</strong> and select <em>Crane Operation (4h)</em> or <em>Major Corrective Maintenance (5h)</em>.</li>
    <li>If current conditions report <strong><code>DELAY</code></strong> or <strong><code>NO-GO</code></strong>, scroll to the <strong>What-If Schedule Explorer</strong>.</li>
    <li>Compare the <code>+3h</code>, <code>+6h</code>, and <code>+12h</code> candidate cards to identify the optimal mobilization slot with zero threshold violations.</li>
  </ol>

  <h3 id="fsec-4-3">4.3 Troubleshooting &amp; Field FAQ</h3>
  <div class="alert alert-note">
    <div class="alert-title">FAQ 1: Why does a task show DELAY when current wind seems calm?</div>
    The engine checks the <strong>entire contiguous duration</strong> of the task. Even if hour 0 is calm, if a wind gust or lightning spike arrives in hour 2 of a 3-hour blade repair, the immediate window is marked unsafe to prevent stranding the crew mid-task.
  </div>
  <div class="alert alert-note">
    <div class="alert-title">FAQ 2: How do I test Offline Mode during a demonstration?</div>
    Tap the <strong>Simulate Offline</strong> toggle in the top right of the mobile header. The app immediately switches to the locally cached forecast and executes the on-device fallback evaluator.
  </div>

</body>
</html>
"""

FUNCTIONAL_OUTLINE = [
    {"title": "Cover Page", "page": 0},
    {"title": "General Index", "page": 1},
    {
        "title": "1. Introduction & Operational Purpose",
        "id": "fsec-1",
        "children": [
            {"title": "1.1 Mission-Critical Field Decision Support", "id": "fsec-1-1"},
            {"title": "1.2 User Personas & Field Responsibilities", "id": "fsec-1-2"},
        ],
    },
    {
        "title": "2. Section 1: Operational Tasks & Safety Decision States",
        "id": "fsec-2",
        "children": [
            {"title": "2.1 Six Standard Siemens Energy Maintenance Scenarios", "id": "fsec-2-1"},
            {"title": "2.2 Operational Decision States: GO, DELAY, and NO-GO", "id": "fsec-2-2"},
            {"title": "2.3 Field Safety Alerts & Compliance Rules", "id": "fsec-2-3"},
        ],
    },
    {
        "title": "3. Section 2: Mobile Application Screens & User Experience",
        "id": "fsec-3",
        "children": [
            {"title": "3.1 Screen 1: Park Header, Connectivity Badge & Language Switcher", "id": "fsec-3-1"},
            {"title": "3.2 Screen 2: Role Switcher & Task Selection Deck", "id": "fsec-3-2"},
            {"title": "3.3 Screen 3: Safety Decision Banner, Hazards & AI Briefing", "id": "fsec-3-3"},
            {"title": "3.4 Screen 4: Interactive What-If Schedule Explorer", "id": "fsec-3-4"},
            {"title": "3.5 Screen 5: Offline Mode & Cached Forecast Banner", "id": "fsec-3-5"},
        ],
    },
    {
        "title": "4. Section 3: Standard Operating Procedure (Step-by-Step Workflow)",
        "id": "fsec-4",
        "children": [
            {"title": "4.1 Pre-Climb Workflow for Site Technicians", "id": "fsec-4-1"},
            {"title": "4.2 Crane Dispatch & What-If Workflow for Site Managers", "id": "fsec-4-2"},
            {"title": "4.3 Troubleshooting & Field FAQ", "id": "fsec-4-3"},
        ],
    },
]


# =============================================================================
# 3. PITCH PRESENTATION SLIDES (16:9 Widescreen Landscape Editorial Style)
# =============================================================================
PRESENTATION_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>AI Safety Field Assistant - Pitch Presentation</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');

    @page {
      size: 297mm 167.0625mm;
      margin: 0;
    }

    * {
      box-sizing: border-box;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      color: #1e293b;
      background-color: #ffffff;
      margin: 0;
      padding: 0;
    }

    .slide {
      width: 297mm;
      height: 167.0625mm;
      padding: 14mm 18mm 12mm 18mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
      position: relative;
      background-color: #ffffff;
      overflow: hidden;
    }

    .slide-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
    }

    .slide-cover {
      justify-content: center;
      background: linear-gradient(135deg, #ffffff 0%, #f0f9ff 100%);
    }

    .badge-k8s {
      display: inline-block;
      align-self: flex-start;
      background-color: #e0f2fe;
      color: #0369a1;
      font-weight: 700;
      font-size: 10pt;
      padding: 6px 16px;
      border-radius: 9999px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-bottom: 18px;
    }

    .slide-cover h1 {
      font-size: 36pt;
      font-weight: 800;
      line-height: 1.12;
      color: #0f172a;
      margin: 0 0 14px 0;
    }

    .slide-cover h1 span {
      color: #326ce5;
    }

    .slide-cover .subtitle {
      font-size: 15pt;
      color: #475569;
      margin-bottom: 28px;
      max-width: 88%;
      line-height: 1.4;
    }

    .cover-meta {
      border-top: 2px solid #cbd5e1;
      padding-top: 18px;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
    }

    .meta-label {
      color: #64748b;
      font-weight: 600;
      text-transform: uppercase;
      font-size: 8.5pt;
      letter-spacing: 0.05em;
    }

    .meta-val {
      color: #0f172a;
      font-weight: 700;
      font-size: 10.5pt;
      margin-top: 3px;
    }

    .section-banner {
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #ffffff;
      padding: 12px 18px;
      border-radius: 8px;
      margin-bottom: 14px;
    }

    .section-banner h2 {
      color: #ffffff;
      margin: 0;
      font-size: 18pt;
      font-weight: 700;
    }

    .section-banner p {
      color: #93c5fd;
      margin: 3px 0 0 0;
      font-size: 9.5pt;
    }

    .grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      align-items: stretch;
    }

    .grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      align-items: stretch;
    }

    .card {
      background-color: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 14px 16px;
    }

    .card h3 {
      margin: 0 0 8px 0;
      font-size: 12pt;
      color: #1e3a8a;
      font-weight: 700;
    }

    .card p, .card li {
      font-size: 9.8pt;
      line-height: 1.45;
      color: #334155;
    }

    .card ul {
      margin: 0;
      padding-left: 18px;
    }

    .card li {
      margin-bottom: 5px;
    }

    .alert {
      padding: 12px 16px;
      border-radius: 6px;
      margin: 10px 0;
      font-size: 10pt;
      border-left: 5px solid;
    }

    .alert-important {
      background-color: #fef2f2;
      border-color: #ef4444;
      color: #991b1b;
    }

    .alert-warning {
      background-color: #fffbeb;
      border-color: #f59e0b;
      color: #92400e;
    }

    .alert-note {
      background-color: #f0f9ff;
      border-color: #0284c7;
      color: #075985;
    }

    .alert-title {
      font-weight: 700;
      margin-bottom: 3px;
      text-transform: uppercase;
      font-size: 8.5pt;
      letter-spacing: 0.05em;
    }

    pre {
      background-color: #0f172a;
      color: #f8fafc;
      font-family: 'JetBrains Mono', monospace;
      font-size: 8.5pt;
      line-height: 1.4;
      padding: 12px 14px;
      border-radius: 6px;
      border-left: 4px solid #38bdf8;
      margin: 8px 0;
      white-space: pre-wrap !important;
    }

    code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9pt;
      background-color: #e2e8f0;
      color: #0f172a;
      padding: 1px 5px;
      border-radius: 4px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 9pt;
      margin-top: 6px;
    }

    th, td {
      border: 1px solid #cbd5e1;
      padding: 7px 10px;
      text-align: left;
    }

    th {
      background-color: #1e293b;
      color: #ffffff;
      font-weight: 600;
    }

    tr:nth-child(even) {
      background-color: #f8fafc;
    }

    .slide-footer {
      border-top: 1px solid #e2e8f0;
      padding-top: 8px;
      display: flex;
      justify-content: space-between;
      font-size: 8.5pt;
      color: #64748b;
    }
  </style>
</head>
<body>

  <!-- SLIDE 1: COVER -->
  <div class="slide slide-cover" id="slide-1">
    <div>
      <div class="badge-k8s">Siemens Energy HackSTEM Challenge • Executive Pitch</div>
      <h1>AI-Powered Field <span>Safety Assistant</span></h1>
      <div class="subtitle">
        Turning Multi-Horizon Weather Forecasts into Deterministic Go / No-Go Decisions, Contiguous Safe Working Windows, and AI-Explained Risk Guidance for Wind-Farm Operations
      </div>
      <div class="cover-meta">
        <div>
          <div class="meta-label">Weather Telemetry</div>
          <div class="meta-val">Siemens MyWeather&amp;Energy API</div>
        </div>
        <div>
          <div class="meta-label">Core Engine</div>
          <div class="meta-val">Deterministic Rules + Hybrid AI Explainer</div>
        </div>
        <div>
          <div class="meta-label">Field Client</div>
          <div class="meta-val">React Native (Expo) • Offline-First • EN/ES/DE</div>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 1 / 8</span>
    </div>
  </div>

  <!-- SLIDE 2: THE PROBLEM IN THE FIELD -->
  <div class="slide" id="slide-2">
    <div class="slide-content">
      <div class="section-banner">
        <h2>1. The Challenge: Weather Hazards in Wind-Farm Operations</h2>
        <p>Why raw weather forecasts are not enough for high-risk maintenance at 100m+ height.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Severe Field Exposure</h3>
          <ul>
            <li><strong>Extreme Working Heights:</strong> Technicians climb <code>100 m+</code> towers and work suspended on turbine blades.</li>
            <li><strong>Multi-Variable Hazards:</strong> Sudden wind gusts, lightning fronts, rain, and high humidity ruin composite blade repairs or destabilize cranes.</li>
            <li><strong>Dead-Zone Connectivity:</strong> Remote onshore and offshore wind parks frequently lack cellular coverage.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Cognitive Load &amp; Operational Risk</h3>
          <ul>
            <li><strong>Raw Charts vs. Decisions:</strong> Interpreting multi-curve weather graphs while wearing heavy PPE leads to human error.</li>
            <li><strong>Contiguous Duration Trap:</strong> A calm hour right now is dangerous if a storm arrives mid-way through a 5-hour blade replacement.</li>
          </ul>
          <div class="alert alert-important" style="margin-top: 12px;">
            <div class="alert-title">The Pivotal Field Question</div>
            <strong>"Can I safely perform this task, at this place, at this time?"</strong>
          </div>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 2 / 8</span>
    </div>
  </div>

  <!-- SLIDE 3: OUR MISSION & VALUE PROPOSITION -->
  <div class="slide" id="slide-3">
    <div class="slide-content">
      <div class="section-banner">
        <h2>2. Our Solution: Purpose-Built Field Safety Decision Assistant</h2>
        <p>Bridging meteorological telemetry and deterministic occupational safety compliance.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <h3>1. Unambiguous Decisions</h3>
          <p>Instant <strong><code>GO</code></strong>, <strong><code>DELAY</code></strong>, or <strong><code>NO-GO</code></strong> badges tailored to the exact role (Site Technician vs. Site Manager) and task profile.</p>
        </div>
        <div class="card">
          <h3>2. Contiguous Safe Windows</h3>
          <p>Sliding-window algorithm guarantees that <strong>all</strong> weather thresholds hold simultaneously for the task's entire required duration (<code>1h</code> to <code>5h</code>).</p>
        </div>
        <div class="card">
          <h3>3. AI Explainability &amp; What-If</h3>
          <p>Natural-language briefings explain <em>why</em> a slot is unsafe and compare <code>+3h</code>, <code>+6h</code>, and <code>+12h</code> schedule shifts.</p>
        </div>
      </div>
      <div class="alert alert-note" style="margin-top: 14px;">
        <div class="alert-title">Offline-First &amp; Trilingual by Design</div>
        Automatic local forecast caching + on-device fallback rule evaluation ensures <strong>100% availability offline</strong>, with instant UI localization in <strong>English (EN)</strong>, <strong>Spanish (ES)</strong>, and <strong>German (DE)</strong>.
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 3 / 8</span>
    </div>
  </div>

  <!-- SLIDE 4: SYSTEM ARCHITECTURE -->
  <div class="slide" id="slide-4">
    <div class="slide-content">
      <div class="section-banner">
        <h2>3. Decoupled System Architecture &amp; Data Flow</h2>
        <p>FastAPI Backend + Deterministic Rules Engine + Hybrid AI Layer + React Native (Expo) Mobile Client.</p>
      </div>
      <div class="grid-2">
        <pre><code>+----------------------------------------------------+
| Siemens Energy MyWeather&amp;Energy Forecast API       |
| (Wind, Gusts, Lightning, Precip, Temp, Humidity)   |
+-------------------------+--------------------------+
                          | Normalized JSON
                          v
+----------------------------------------------------+
| FastAPI Backend (Python 3.10+ / Pydantic v2)       |
|  1. Deterministic Threshold Evaluator (O(N) scan)  |
|  2. Contiguous Safe Working Window Finder          |
|  3. AI Briefing Synthesizer &amp; What-If Simulator    |
+-------------------------+--------------------------+
                          | REST API + Local Cache
                          v
+----------------------------------------------------+
| React Native (Expo SDK 58) Mobile Client           |
|  - Role Switcher, Decision Banner, What-If Cards   |
|  - Offline Forecast Cache + Local Fallback Engine  |
+----------------------------------------------------+</code></pre>
        <div class="card">
          <h3>Architectural Highlights</h3>
          <ul>
            <li><strong>Zero AI Hallucination on Thresholds:</strong> Safety limits are enforced deterministically in code; AI never overrides a physical threshold violation.</li>
            <li><strong>Isomorphic Fallback Engine:</strong> The exact sliding-window logic runs both in Python (FastAPI) and TypeScript (on-device offline fallback).</li>
            <li><strong>Modular Monorepo:</strong> Unified repository with OpenSpec specifications, pytest suite, Docker Compose, and zero-LaTeX Docs-as-Code pipeline.</li>
          </ul>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 4 / 8</span>
    </div>
  </div>

  <!-- SLIDE 5: ROLE-AWARE OPERATIONAL SCENARIOS -->
  <div class="slide" id="slide-5">
    <div class="slide-content">
      <div class="section-banner">
        <h2>4. Role-Aware Operational Tasks &amp; Safety Thresholds</h2>
        <p>Six standard wind-turbine maintenance scenarios across Site Technician and Site Manager roles.</p>
      </div>
      <table>
        <thead>
          <tr>
            <th>Operational Task</th>
            <th>Role</th>
            <th>Contiguous Window</th>
            <th>Max Wind</th>
            <th>Max Gusts</th>
            <th>Max Lightning</th>
            <th>Max Precip</th>
            <th>Humidity / Temp</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Blade Delamination Repair</strong></td>
            <td>Technician</td>
            <td><code>3 Hours</code></td>
            <td><code>10 m/s</code></td>
            <td><code>12 m/s</code></td>
            <td><code>&lt; 5%</code></td>
            <td><code>&lt; 1.0 mm/h</code></td>
            <td><code>&lt;= 85% RH</code> (5..35°C)</td>
          </tr>
          <tr>
            <td><strong>Blade Replacement</strong></td>
            <td>Technician</td>
            <td><code>5 Hours</code></td>
            <td><code>8 m/s</code></td>
            <td><code>10 m/s</code></td>
            <td><code>&lt; 2%</code></td>
            <td><code>0.0 mm/h</code></td>
            <td><code>&lt;= 95% RH</code> (0..35°C)</td>
          </tr>
          <tr>
            <td><strong>Tower / Nacelle Inspection</strong></td>
            <td>Technician</td>
            <td><code>2 Hours</code></td>
            <td><code>12 m/s</code></td>
            <td><code>15 m/s</code></td>
            <td><code>&lt; 5%</code></td>
            <td><code>&lt; 2.0 mm/h</code></td>
            <td><code>&lt;= 95% RH</code> (-5..38°C)</td>
          </tr>
          <tr>
            <td><strong>Crane Operation</strong></td>
            <td>Manager</td>
            <td><code>4 Hours</code></td>
            <td><code>9 m/s</code></td>
            <td><code>11 m/s</code></td>
            <td><code>&lt; 1%</code></td>
            <td><code>&lt; 0.5 mm/h</code></td>
            <td><code>&lt;= 95% RH</code> (-5..35°C)</td>
          </tr>
          <tr>
            <td><strong>Major Corrective Maint.</strong></td>
            <td>Manager</td>
            <td><code>5 Hours</code></td>
            <td><code>10 m/s</code></td>
            <td><code>12 m/s</code></td>
            <td><code>&lt; 3%</code></td>
            <td><code>&lt; 1.0 mm/h</code></td>
            <td><code>&lt;= 95% RH</code> (-5..35°C)</td>
          </tr>
          <tr>
            <td><strong>Site Access Authorization</strong></td>
            <td>Manager</td>
            <td><code>1 Hour</code></td>
            <td><code>15 m/s</code></td>
            <td><code>18 m/s</code></td>
            <td><code>&lt; 10%</code></td>
            <td><code>&lt; 5.0 mm/h</code></td>
            <td><code>&lt;= 100% RH</code> (-10..40°C)</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 5 / 8</span>
    </div>
  </div>

  <!-- SLIDE 6: THE AI ADVANTAGE & WHAT-IF EXPLORER -->
  <div class="slide" id="slide-6">
    <div class="slide-content">
      <div class="section-banner">
        <h2>5. The AI Advantage: Risk Explainability &amp; What-If Explorer</h2>
        <p>Actionable natural-language briefings and proactive schedule shift optimization.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>AI Natural-Language Safety Briefing</h3>
          <p>Instead of raw numbers, the assistant synthesizes exact threshold violations and points the crew to the next verified safe window:</p>
          <div class="alert alert-warning">
            <div class="alert-title">Live Briefing Output (08:00 UTC)</div>
            "<strong>DELAY</strong> advised for <strong>Blade Delamination Repair</strong> at Hardegsen Wind Park. Current conditions violate 3 limits (Wind 12.0 m/s &gt; 10.0 m/s; Lightning 25% &gt; 5%; Humidity 88% &gt; 85%). Postpone execution until the verified <strong>5h safe window from 12:00 to 17:00 UTC</strong>."
          </div>
        </div>
        <div class="card">
          <h3>Interactive "What-If" Schedule Explorer</h3>
          <p>Managers and technicians test schedule offsets (<code>+3h</code>, <code>+6h</code>, <code>+12h</code>) with a single tap:</p>
          <pre><code>What-If Query: Blade Delamination Repair (3h)
------------------------------------------------
[+3h | 11:00 UTC] -> DELAY (1 violation left)
[+6h | 14:00 UTC] -> GO    (0 violations - Optimal)
[+12h| 20:00 UTC] -> DELAY (Evening gusts 12.8 m/s)
------------------------------------------------
AI Recommendation: Shift start by +6h (14:00 UTC)
for an immediate GO window with zero violations.</code></pre>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 6 / 8</span>
    </div>
  </div>

  <!-- SLIDE 7: SCALABILITY, COST EFFICIENCY & OFFLINE RESILIENCE -->
  <div class="slide" id="slide-7">
    <div class="slide-content">
      <div class="section-banner">
        <h2>6. Technical Feasibility: Scalability, Cost &amp; Offline Resilience</h2>
        <p>Engineered for global wind-park fleet deployment with minimal operational overhead.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <h3>Zero-Cost Routine Checks</h3>
          <ul>
            <li>Deterministic threshold and sliding-window calculations run in <code>&lt; 5 ms</code> at <strong>zero marginal cloud cost</strong>.</li>
            <li>Scales effortlessly across thousands of wind turbines and technicians.</li>
          </ul>
        </div>
        <div class="card">
          <h3>90%+ LLM Cost Reduction</h3>
          <ul>
            <li>Hybrid architecture invokes AI synthesis strictly for narrative briefings and multi-slot What-If comparisons.</li>
            <li>Deterministic pre-filtering prevents redundant LLM token consumption.</li>
          </ul>
        </div>
        <div class="card">
          <h3>100% Offline Availability</h3>
          <ul>
            <li>Preemptive local caching stores 48-hour normalized forecasts on device.</li>
            <li>On-device TypeScript fallback engine guarantees full safety evaluation in cellular dead zones.</li>
          </ul>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 7 / 8</span>
    </div>
  </div>

  <!-- SLIDE 8: ROADMAP & CONCLUSION -->
  <div class="slide" id="slide-8">
    <div class="slide-content">
      <div class="section-banner">
        <h2>7. Hackathon to Incubathon Roadmap &amp; Live Prototype</h2>
        <p>From working full-stack prototype to enterprise field deployment with Siemens Energy.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Phase 1: Hackathon Deliverable (Completed)</h3>
          <ul>
            <li><strong>FastAPI Backend:</strong> Weather ingestion, 6 task profiles, sliding-window rules engine, AI briefing synthesizer, and What-If API.</li>
            <li><strong>React Native (Expo) Mobile App:</strong> Role switcher, Go/Delay/No-Go UI, What-If explorer, offline cache fallback, and EN/ES/DE i18n.</li>
            <li><strong>Docs-as-Code &amp; OpenSpec:</strong> Automated editorial PDF reports and verified specification coverage.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Phase 2: Incubathon Pilot (Jan – Jun 2027)</h3>
          <ul>
            <li><strong>Live Enterprise API:</strong> Direct authenticated integration with production Siemens MyWeather&amp;Energy endpoints.</li>
            <li><strong>SCADA &amp; Push Alerts:</strong> Real-time turbine anemometer correlation and push notifications for sudden lightning fronts.</li>
            <li><strong>Field Crew Pilot:</strong> Validation with Siemens Energy onshore and offshore service teams.</li>
          </ul>
        </div>
      </div>
      <div class="alert alert-note" style="margin-top: 12px;">
        <div class="alert-title">Ready for Live Demonstration</div>
        <strong>Can I safely perform this task, at this place, at this time?</strong> — Answered with deterministic precision, AI clarity, and offline resilience.
      </div>
    </div>
    <div class="slide-footer">
      <span>Siemens Energy HackSTEM Challenge • AI Safety Assistant</span>
      <span>Slide 8 / 8</span>
    </div>
  </div>

</body>
</html>
"""

PRESENTATION_OUTLINE = [
    {"title": "Slide 1: Cover — AI-Powered Field Safety Assistant", "page": 0},
    {"title": "Slide 2: The Challenge — Weather Hazards in Wind-Farm Operations", "page": 1},
    {"title": "Slide 3: Our Solution — Purpose-Built Field Safety Decision Assistant", "page": 2},
    {"title": "Slide 4: Decoupled System Architecture & Data Flow", "page": 3},
    {"title": "Slide 5: Role-Aware Operational Tasks & Safety Thresholds", "page": 4},
    {"title": "Slide 6: The AI Advantage — Risk Explainability & What-If Explorer", "page": 5},
    {"title": "Slide 7: Technical Feasibility — Scalability, Cost & Offline Resilience", "page": 6},
    {"title": "Slide 8: Hackathon to Incubathon Roadmap & Live Prototype", "page": 7},
]


# =============================================================================
# COMPILER & PYPDF BOOKMARK INJECTION
# =============================================================================
def find_chrome_binary() -> str:
    chrome_candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    for cand in chrome_candidates:
        if os.path.exists(cand):
            return cand
        found = shutil.which(cand)
        if found:
            return found
    raise FileNotFoundError(
        "ERROR: Google Chrome or Chromium was not found. Please install Google Chrome."
    )


def add_pdf_bookmarks(pdf_path: str, outline_structure: list) -> None:
    """Injects hierarchical Document Outlines (sidebar bookmarks) into the PDF using pypdf."""
    import pypdf

    print(f"  -> Injecting hierarchical PDF sidebar bookmarks into: {os.path.relpath(pdf_path, WORKSPACE_DIR)}")
    reader = pypdf.PdfReader(pdf_path)
    writer = pypdf.PdfWriter()
    writer.append(reader)

    def get_page(target_id: str):
        for key in (target_id, "/" + target_id):
            if key in reader.named_destinations:
                return reader.get_destination_page_number(reader.named_destinations[key])
        return None

    def add_items(items, parent=None):
        for item in items:
            p_num = item.get("page")
            if p_num is None and "id" in item:
                p_num = get_page(item["id"])
            if p_num is not None:
                node = writer.add_outline_item(title=item["title"], page_number=p_num, parent=parent)
                if "children" in item:
                    add_items(item["children"], parent=node)

    add_items(outline_structure)

    temp_path = pdf_path + ".tmp"
    with open(temp_path, "wb") as f:
        writer.write(f)
    os.replace(temp_path, pdf_path)


def compile_document(
    name: str,
    html_content: str,
    html_path: str,
    pdf_path: str,
    outline_structure: list,
    chrome_bin: str,
) -> None:
    os.makedirs(os.path.dirname(html_path), exist_ok=True)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[{name}] HTML generated: {os.path.relpath(html_path, WORKSPACE_DIR)}")

    if os.path.exists(pdf_path):
        os.remove(pdf_path)

    cmd = [
        chrome_bin,
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--enable-local-file-accesses",
        "--user-data-dir=/tmp/chrome-hackstem-pdf",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    print(f"[{name}] Compiling PDF via Headless Chrome...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0 or not os.path.exists(pdf_path):
        print(f"ERROR compiling {pdf_path}:", file=sys.stderr)
        print(res.stderr, file=sys.stderr)
        sys.exit(1)

    add_pdf_bookmarks(pdf_path, outline_structure)
    size_kb = os.path.getsize(pdf_path) / 1024.0
    print(f"[{name}] Success: {os.path.relpath(pdf_path, WORKSPACE_DIR)} ({size_kb:.1f} KB)\n")


def main() -> None:
    chrome_bin = find_chrome_binary()
    print(f"Using Chrome binary: {chrome_bin}\n")

    compile_document(
        name="1/3 Technical Analysis",
        html_content=TECHNICAL_HTML,
        html_path=TECH_HTML_PATH,
        pdf_path=TECH_PDF_PATH,
        outline_structure=TECHNICAL_OUTLINE,
        chrome_bin=chrome_bin,
    )

    compile_document(
        name="2/3 Functional Manual",
        html_content=FUNCTIONAL_HTML,
        html_path=FUNC_HTML_PATH,
        pdf_path=FUNC_PDF_PATH,
        outline_structure=FUNCTIONAL_OUTLINE,
        chrome_bin=chrome_bin,
    )

    compile_document(
        name="3/3 Pitch Presentation",
        html_content=PRESENTATION_HTML,
        html_path=PRES_HTML_PATH,
        pdf_path=PRES_PDF_PATH,
        outline_structure=PRESENTATION_OUTLINE,
        chrome_bin=chrome_bin,
    )


if __name__ == "__main__":
    main()
