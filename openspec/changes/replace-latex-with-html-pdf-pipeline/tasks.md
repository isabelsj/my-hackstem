# Tasks

## 1. Remove Legacy LaTeX Templates and Clean Markdown Sources

- [x] 1.1 Delete `docs/templates/header.tex` and `docs/templates/beamer-header.tex` (and `docs/templates/` directory) and verify no `.tex` files remain in the repository.
- [x] 1.2 Remove all LaTeX macros, Beamer frontmatter, and inline TeX math expressions (`\begin{quote}`, `\textbf{...}`, `$m/s$`, `$^\circ C$`) from `docs/technical/technical-analysis.md`, `docs/functional/functional-manual.md`, and `docs/presentation/slides.md`, and verify with grep that zero LaTeX commands remain.

## 2. Python Editorial HTML5/CSS3 & Headless Chrome PDF Pipeline

- [x] 2.1 Add `pypdf>=4.0.0` to `src/backend/requirements.txt` and ensure `pypdf` is installed in the Python environment used by the documentation pipeline, verifying `python3 -c "import pypdf"` succeeds.
- [x] 2.2 Implement `scripts/generate_html_pdf.py` following the editorial style and architecture of `poc-training-k8s-cluster-kubeadm/scripts/generate_html_pdf.py` to generate `docs/technical/technical-analysis.html` and compile `docs/technical/technical-analysis.pdf` (A4 portrait) with cover metadata grid, TOC card, dark gradient section banners, dark code blocks, ASCII diagrams, alerts, and `pypdf` sidebar outlines.
- [x] 2.3 Extend `scripts/generate_html_pdf.py` to generate `docs/functional/functional-manual.html` and compile `docs/functional/functional-manual.pdf` (A4 portrait) with the same editorial design system and `pypdf` sidebar outlines.
- [x] 2.4 Extend `scripts/generate_html_pdf.py` to generate `docs/presentation/pitch-presentation.html` and compile `docs/presentation/pitch-presentation.pdf` (16:9 widescreen landscape slide deck) sharing the same visual identity, typography, badges, and `pypdf` slide bookmarks.

## 3. Build Entrypoint, Documentation & End-to-End Verification

- [x] 3.1 Update `scripts/build-docs.sh` to remove Pandoc/XeLaTeX checks, validate Python 3 and Google Chrome / Chromium availability, execute `scripts/generate_html_pdf.py`, and verify all 3 HTML and 3 PDF files are generated.
- [x] 3.2 Update root `README.md` to reflect the zero-LaTeX HTML5/CSS3 + Headless Chrome + `pypdf` documentation pipeline and verify no outdated Pandoc/XeLaTeX/Beamer instructions remain.
- [x] 3.3 Execute `bash scripts/build-docs.sh` end-to-end and verify that `technical-analysis.pdf`, `functional-manual.pdf`, and `pitch-presentation.pdf` render cleanly with the new editorial layout and populated PDF outline bookmarks.
