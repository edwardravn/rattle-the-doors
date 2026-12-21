#!/usr/bin/env bash
# Build the EPUB and PDF editions of "Rattle the Doors" into dist/.
#
# Usage:   ./build.sh            # both formats
#          ./build.sh epub       # EPUB only
#          ./build.sh pdf        # PDF only
#
# Requires: pandoc 3.x; for the PDF also XeLaTeX (TeX Live, with tcolorbox, fvextra,
# eso-pic, newunicodechar), the TeX Gyre Termes/Heros and DejaVu Sans Mono fonts,
# img2pdf and pdfunite (poppler-utils). See README.md.
set -euo pipefail
cd "$(dirname "$0")"

STAGE="${1:-all}"
SRC="book/rattle-the-doors.md"
META="book/metadata.yaml"
COVER="covers/rattle-the-doors.png"
NAME="Rattle the Doors"
mkdir -p dist build/tmp

need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing required tool: $1" >&2; exit 1; }; }
need pandoc

if [[ "$STAGE" == "all" || "$STAGE" == "epub" ]]; then
  echo ">>> EPUB"
  pandoc --metadata-file="$META" "$SRC" \
    -f markdown -t epub3 \
    --toc --toc-depth=2 \
    --css build/epub.css \
    --epub-cover-image "$COVER" \
    -o "dist/${NAME}.epub"
  echo "    dist/${NAME}.epub"
fi

if [[ "$STAGE" == "all" || "$STAGE" == "pdf" ]]; then
  need xelatex; need img2pdf; need pdfunite
  echo ">>> PDF"
  img2pdf "$COVER" --pagesize A4 -o build/tmp/cover.pdf
  pandoc --metadata-file="$META" "$SRC" \
    -f markdown \
    --pdf-engine=xelatex \
    --lua-filter=build/boxes.lua \
    --include-in-header=build/preamble.tex \
    --toc --toc-depth=2 \
    --top-level-division=part \
    -V documentclass=report \
    -V geometry:"a4paper,margin=2.4cm" \
    -V mainfont="TeX Gyre Termes" \
    -V sansfont="TeX Gyre Heros" \
    -V monofont="DejaVu Sans Mono" \
    -V colorlinks=true -V linkcolor=blue -V urlcolor=blue -V toccolor=black \
    -o build/tmp/body.pdf
  pdfunite build/tmp/cover.pdf build/tmp/body.pdf "dist/${NAME}.pdf"
  echo "    dist/${NAME}.pdf"
fi

echo "Done."
