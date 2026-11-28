# documentation-toolchain Specification

## Purpose

Automates the compilation of Markdown documentation into executive technical reports, functional user manuals, and presentation slides in PDF.

## Requirements

### Requirement: Automated PDF Compilation
The documentation toolchain SHALL compile project documentation into formatted HTML5 editorial files and PDF documents using Python, HTML5/CSS3 print stylesheets (`@page`), headless Chrome/Chromium, and PDF outline bookmark injection without any LaTeX, XeLaTeX, Beamer, or Pandoc dependency.

#### Scenario: Compile all project documents
- **WHEN** the documentation build script (`scripts/build-docs.sh` or `python3 scripts/generate_html_pdf.py`) is executed
- **THEN** the system generates the intermediate editorial HTML files (`docs/technical/technical-analysis.html`, `docs/functional/functional-manual.html`, `docs/presentation/pitch-presentation.html`) and compiles `docs/technical/technical-analysis.pdf` (A4 portrait), `docs/functional/functional-manual.pdf` (A4 portrait), and `docs/presentation/pitch-presentation.pdf` (16:9 widescreen landscape) in English with navigable PDF sidebar bookmarks

### Requirement: Monorepo Documentation Integrity
The documentation toolchain SHALL verify that all embedded architecture diagrams, code listings, tables, and alerts compile without rendering errors, scrollbars, or LaTeX markup artifacts.

#### Scenario: Build failure on missing asset
- **WHEN** headless Chrome/Chromium or a referenced image, source, or asset is missing
- **THEN** build script exits with a non-zero exit code and reports the missing dependency

### Requirement: Editorial Visual Design System and Navigable Outlines
The generated PDF reports SHALL implement the executive editorial visual style (Inter and JetBrains Mono typography, pill category badge, title with accent highlight, 2-column cover metadata grid, dedicated TOC card, dark gradient section banners, dark code blocks with `pre-wrap` overflow protection, semantic alert boxes, and dark-header tables) and embed hierarchical PDF Document Outlines for sidebar navigation.

#### Scenario: Verify editorial layout and PDF bookmarks
- **WHEN** a generated PDF deliverable is inspected
- **THEN** it contains the cover metadata grid, styled section banners, zero horizontal scrollbars on code or diagram blocks, and a populated hierarchical bookmark tree in the PDF outline
