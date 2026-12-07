#!/usr/bin/env bash
# Rebuild every SVG + PNG from the data in ./data. Needs: python3, Pillow, rsvg-convert (librsvg), Inter font installed.
set -euo pipefail
cd "$(dirname "$0")"
if [[ -e build ]]; then
  echo "Remove or move the existing build directory before regenerating maps." >&2
  exit 1
fi
(cd src && python3 render_waterfront.py && python3 render_city.py)
mkdir -p svg/previews png
for name in locations lunch-walk city; do
  mv "build/squiggleconf-map-$name.svg" svg/
  for theme in dark light; do
    mv "build/squiggleconf-map-$name-preview-$theme.svg" svg/previews/
    rsvg-convert -w 3840 "svg/previews/squiggleconf-map-$name-preview-$theme.svg" -o "png/squiggleconf-map-$name-$theme.png"
  done
done
mv build/squiggleconf-map-city-site.svg svg/
rmdir build
echo "done: svg/ (themeable), svg/previews/ (literal colors), png/ (3840x2160)"
