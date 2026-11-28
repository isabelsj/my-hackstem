#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

echo "=== Building Project Documentation (Zero-LaTeX Editorial HTML5/CSS3 -> PDF Pipeline) ==="

# Prefer backend virtualenv Python (which includes pypdf), fallback to python3
PYTHON_BIN="${ROOT_DIR}/src/backend/.venv/bin/python3"
if [ ! -x "${PYTHON_BIN}" ]; then
    if command -v python3 >/dev/null 2>&1; then
        PYTHON_BIN="$(command -v python3)"
    else
        echo "ERROR: python3 is not installed or not in PATH." >&2
        exit 1
    fi
fi

# Verify Chrome / Chromium availability
CHROME_FOUND=0
for cand in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "google-chrome" \
    "google-chrome-stable" \
    "chromium" \
    "chromium-browser"; do
    if [ -x "${cand}" ] || command -v "${cand}" >/dev/null 2>&1; then
        CHROME_FOUND=1
        break
    fi
done

if [ "${CHROME_FOUND}" -ne 1 ]; then
    echo "ERROR: Google Chrome or Chromium is required for headless PDF compilation." >&2
    exit 1
fi

# Verify required Markdown source files exist
for src_md in \
    "${ROOT_DIR}/docs/technical/technical-analysis.md" \
    "${ROOT_DIR}/docs/functional/functional-manual.md" \
    "${ROOT_DIR}/docs/presentation/slides.md"; do
    if [ ! -f "${src_md}" ]; then
        echo "ERROR: Missing required documentation source file: ${src_md}" >&2
        exit 1
    fi
done

"${PYTHON_BIN}" "${SCRIPT_DIR}/generate_html_pdf.py"

echo "=== All Editorial HTML5 & PDF Documentation Compiled Successfully ==="
ls -lh "${ROOT_DIR}/docs/technical/technical-analysis.html" \
       "${ROOT_DIR}/docs/technical/technical-analysis.pdf" \
       "${ROOT_DIR}/docs/functional/functional-manual.html" \
       "${ROOT_DIR}/docs/functional/functional-manual.pdf" \
       "${ROOT_DIR}/docs/presentation/pitch-presentation.html" \
       "${ROOT_DIR}/docs/presentation/pitch-presentation.pdf"
