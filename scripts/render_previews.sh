#!/bin/bash
# Render every SVG in a diagrams dir to PNG (rsvg-convert) and stack them in pairs for review.
#   scripts/render_previews.sh <diagrams-dir> [out-dir]
set -euo pipefail
DIR=${1:?diagrams dir}; OUT=${2:-/tmp/diagram-previews}
mkdir -p "$OUT"
command -v rsvg-convert >/dev/null || { echo "need rsvg-convert (librsvg2-bin)"; exit 1; }
for f in "$DIR"/*.svg; do rsvg-convert "$f" -o "$OUT/$(basename "${f%.svg}").png"; done
if command -v convert >/dev/null; then
  mapfile -t P < <(ls "$OUT"/[0-9]*.png 2>/dev/null | grep -v sheet)
  for ((i = 0; i < ${#P[@]}; i += 2)); do
    convert "${P[@]:i:2}" -background white -append "$OUT/sheet_$((i / 2)).png"
  done
fi
ls "$OUT"
echo "Now LOOK at every image (overlapping text, arrows through boxes, clipped labels)."
