# Design: Zero-LaTeX Editorial HTML5/CSS3 & Headless Chrome PDF Pipeline

## Context

See `proposal.md` for motivation and scope.
Currently, `scripts/build-docs.sh` invokes `pandoc --pdf-engine=xelatex` using `docs/templates/header.tex` and `docs/templates/beamer-header.tex`. Furthermore, the Markdown sources (`docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, `docs/presentation/slides.md`) contain embedded LaTeX macros (`\begin{quote}`, `\textbf{...}`) and inline TeX math expressions (`$m/s$`, `$100\,m+$`).

The target reference pipeline in `/Users/miguel/git/poc-training-k8s-cluster-kubeadm/scripts/generate_html_pdf.py` produces `k8s-cluster-kubeadm.pdf` by writing self-contained editorial HTML5/CSS3 files, rendering them via headless Google Chrome / Chromium (`--headless --print-to-pdf`), and post-processing the resulting PDFs with `pypdf` to inject hierarchical sidebar bookmarks (*Document Outlines*) mapped to section anchor IDs.

## Goals / Non-Goals

**Goals:**
- Completely eliminate all LaTeX, XeLaTeX, Beamer, and Pandoc usage, templates, and syntax across the repository.
- Replicate the exact visual design system and pipeline structure of `poc-training-k8s-cluster-kubeadm` (`scripts/generate_html_pdf.py`) for all three English deliverables:
  1. `docs/technical/technical-analysis.html` -> `docs/technical/technical-analysis.pdf` (A4 portrait executive report).
  2. `docs/functional/functional-manual.html` -> `docs/functional/functional-manual.pdf` (A4 portrait operational manual).
  3. `docs/presentation/pitch-presentation.html` -> `docs/presentation/pitch-presentation.pdf` (16:9 widescreen slide presentation sharing the same editorial identity).
- Inject navigable PDF Document Outlines into each compiled PDF via `pypdf`.
- Keep `scripts/build-docs.sh` as the single CLI entrypoint delegating to `python3 scripts/generate_html_pdf.py`.

**Non-Goals:**
- Changing backend FastAPI business logic or React Native mobile application code.
- Introducing external cloud PDF rendering APIs.

## Decisions

### 1. Pipeline Architecture (`scripts/generate_html_pdf.py` + Headless Chrome + `pypdf`)
- **Choice**: Author `scripts/generate_html_pdf.py` mirroring `poc-training-k8s-cluster-kubeadm/scripts/generate_html_pdf.py`, which generates the intermediate `.html` files in `docs/technical/`, `docs/functional/`, and `docs/presentation/`, invokes headless Chrome/Chromium with `--headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=<output.pdf>`, and runs `add_pdf_bookmarks()` via `pypdf`.
- **Rationale**: Matches the user's reference repository 1:1, works natively on macOS (using `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`) and Linux (`google-chrome` / `chromium`), and requires zero TeX installations.
- **Alternatives considered**:
  - *WeasyPrint / wkhtmltopdf*: Lacks full modern CSS Grid/Flexbox fidelity and requires system Cairo/Pango libraries.
  - *Pandoc + LaTeX*: Explicitly rejected by the user ("no quiero utilizar latex de ninguna forma").

### 2. Shared Editorial Design System (A4 Reports & 16:9 Slides)
- **Choice**: Use a unified CSS design language across all three documents based on `poc-training-k8s-cluster-kubeadm`:
  - **Typography**: Google Fonts `Inter` (`300..800`) for body/headings and `JetBrains Mono` (`400..700`) for code listings, terminal outputs, and ASCII diagrams.
  - **Color Palette**: Slate dark (`#0f172a`, `#1e293b`), primary accent blue (`#326ce5`, `#1e3a8a`), badge sky blue (`#e0f2fe` / `#0369a1`), subtle surface (`#f8fafc`), border (`#cbd5e1`, `#e2e8f0`).
  - **A4 Reports (`technical-analysis.pdf` & `functional-manual.pdf`)**:
    - `@page { size: A4 portrait; margin: 18mm 14mm 18mm 14mm; }` with `@bottom-left` document title and `@bottom-right` page counter.
    - `.cover` full-height page with `.badge-k8s` pill badge, `28pt` title with `<span>` blue highlight, `.subtitle`, and 2-column `.cover-meta` specification grid.
    - `.toc` dedicated index page with hierarchical anchor links.
    - `.section-banner` dark gradient (`linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%)`) for major sections.
    - `pre` dark terminal blocks (`#0f172a`, left border `#38bdf8`, `white-space: pre-wrap !important; word-break: break-all !important; overflow: visible !important;`).
    - `.diagram-box` light card for ASCII architecture diagrams.
    - `.alert` semantic callouts (`alert-warning`, `alert-important`, `alert-note`, `alert-caution`).
  - **16:9 Presentation (`pitch-presentation.pdf`)**:
    - `@page { size: 297mm 167.0625mm; margin: 0; }` (exact 16:9 landscape aspect ratio) with each `.slide` occupying `100vw` x `100vh` (`page-break-after: always`).
    - Cover slide and section slides using the same `.badge-k8s`, dark gradient banners, grid cards, `.alert` callouts, and dark code/metric blocks.

### 3. PDF Outline / Bookmark Injection with `pypdf`
- **Choice**: Use `pypdf` (`PdfReader` / `PdfWriter.add_outline_item`) to map HTML `id` attributes (`reader.named_destinations`) and slide page indices into a hierarchical PDF bookmark tree. Ensure `pypdf` is available in the Python environment used by `scripts/build-docs.sh` (e.g. `src/backend/.venv` or user Python environment).
- **Rationale**: Chrome headless generates named destinations for HTML IDs (`#sec-1`, `#sec-1-1`, etc.), and `pypdf` links them into the PDF's sidebar outline exactly as in `k8s-cluster-kubeadm.pdf`.

### 4. Markdown Clean-up & Template Removal
- **Choice**: Delete `docs/templates/header.tex` and `docs/templates/beamer-header.tex` (and remove `docs/templates/` if empty). Strip all LaTeX commands (`\begin{quote}`, `\end{quote}`, `\textbf{...}`, `$m/s$`, `$^\circ C$`, YAML `documentclass`/`theme: metropolis`) from `docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, and `docs/presentation/slides.md`, replacing them with clean Markdown and GitHub-style alerts (`> [!IMPORTANT]`, `> [!WARNING]`, `> [!NOTE]`).

## Risks / Trade-offs

- **[Risk]**: `pypdf` may not be installed in the system global Python on macOS (PEP 668 externally managed environment).
  → **Mitigation**: Declare `pypdf>=4.0.0` in `src/backend/requirements.txt` and configure `scripts/build-docs.sh` to automatically use `src/backend/.venv/bin/python3` (installing `pypdf` into `.venv` if missing) before falling back to system `python3`.
- **[Risk]**: Headless Chrome flags vary slightly across Chrome versions regarding local file access and temporary profile locks.
  → **Mitigation**: Use a dedicated temporary `--user-data-dir=/tmp/chrome-hackstem-pdf` and standard headless flags (`--headless --no-sandbox --disable-gpu --allow-file-access-from-files --enable-local-file-accesses --no-pdf-header-footer`).

## Migration Plan

1. Remove `docs/templates/header.tex` and `docs/templates/beamer-header.tex`.
2. Clean LaTeX syntax from `docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, and `docs/presentation/slides.md`.
3. Add `pypdf>=4.0.0` to `src/backend/requirements.txt` and install it in `src/backend/.venv`.
4. Implement `scripts/generate_html_pdf.py` generating `technical-analysis.html/.pdf`, `functional-manual.html/.pdf`, and `pitch-presentation.html/.pdf` with full editorial CSS and `pypdf` outlines.
5. Update `scripts/build-docs.sh` and `README.md` to use the new zero-LaTeX pipeline and verify all three compiled PDFs.
