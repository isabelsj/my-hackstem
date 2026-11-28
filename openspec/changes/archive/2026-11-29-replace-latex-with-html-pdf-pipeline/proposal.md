# Proposal: Replace LaTeX/Pandoc with Editorial HTML5/CSS3 & Headless Chrome PDF Pipeline

## Why

The current documentation toolchain depends on Pandoc, XeLaTeX, and Beamer (`docs/templates/header.tex` and `docs/templates/beamer-header.tex`), which require heavyweight TeX Live installations, embed fragile LaTeX macros (`\textbf`, `\begin{quote}`, `$m/s$`) inside Markdown documents, and produce an academic look rather than a modern cloud-native editorial layout. Replacing LaTeX completely with a Python-driven HTML5/CSS3 + Google Chrome Headless + `pypdf` pipeline achieves the exact executive editorial aesthetic of `k8s-cluster-kubeadm.pdf` (Inter & JetBrains Mono typography, pill badges, 2-column cover metadata grid, styled TOC card, dark gradient section banners, dark code blocks, semantic alert boxes, and PDF sidebar outline bookmarks) without any LaTeX dependencies.

## What Changes

- **BREAKING**: Remove all LaTeX, XeLaTeX, Beamer, and Pandoc dependencies and delete `docs/templates/header.tex` and `docs/templates/beamer-header.tex`.
- Create an automated Python HTML/PDF compilation pipeline (`scripts/generate_html_pdf.py`, invoked by `scripts/build-docs.sh`) mirroring the architecture and editorial design system of `poc-training-k8s-cluster-kubeadm/scripts/generate_html_pdf.py`.
- Generate rich intermediate editorial HTML5/CSS3 documents alongside the three English PDF deliverables:
  - `docs/technical/technical-analysis.html` -> `docs/technical/technical-analysis.pdf` (A4 portrait executive report with cover, metadata grid, TOC card, gradient section banners, ASCII architecture diagrams, dark tables, and semantic alerts).
  - `docs/functional/functional-manual.html` -> `docs/functional/functional-manual.pdf` (A4 portrait operational manual with the same editorial design system).
  - `docs/presentation/pitch-presentation.html` -> `docs/presentation/pitch-presentation.pdf` (16:9 widescreen landscape slide deck sharing the exact visual identity, color palette, typography, badges, and callout components).
- Inject hierarchical PDF sidebar bookmarks (*Document Outlines*) into all generated PDFs using `pypdf`.
- Clean all LaTeX syntax and macros (`\begin{quote}`, `\textbf{...}`, inline TeX math `$...$`) from `docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, and `docs/presentation/slides.md`, and update `README.md` to document the new zero-LaTeX documentation pipeline.

## Capabilities

### New Capabilities
<!-- None -->

### Modified Capabilities
- `documentation-toolchain`: Replace the Pandoc and LaTeX/Beamer compilation requirement with the zero-LaTeX Python + HTML5/CSS3 (`@page` print layout) + Headless Chrome/Chromium + `pypdf` bookmark injection toolchain generating the intermediate HTML files and final PDF deliverables.

## Impact

- **Documentation Pipeline**: `scripts/generate_html_pdf.py` (new) and `scripts/build-docs.sh` (updated to invoke the Python HTML/Chrome PDF pipeline and verify Chrome/Chromium + Python 3 instead of Pandoc/XeLaTeX).
- **Templates & Assets**: Removal of `docs/templates/header.tex` and `docs/templates/beamer-header.tex`. Generation of `docs/technical/technical-analysis.html`, `docs/functional/functional-manual.html`, and `docs/presentation/pitch-presentation.html`.
- **Markdown Sources & Docs**: `docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, `docs/presentation/slides.md`, and `README.md` updated to remove all LaTeX markup and references.
- **Compiled Deliverables**: `docs/technical/technical-analysis.pdf`, `docs/functional/functional-manual.pdf`, and `docs/presentation/pitch-presentation.pdf` recompiled with the new editorial style and navigable PDF outlines.
