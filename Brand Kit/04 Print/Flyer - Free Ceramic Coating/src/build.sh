#!/bin/bash
# Rebuilds the flyer PDF (A5 + 3 mm bleed) and a PNG preview from flyer.html. Needs Google Chrome.
cd "$(dirname "$0")"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="../Monsoor-Flyer-Free-Ceramic-Coating-A5"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="$OUT-print-3mm-bleed.pdf" "file://$PWD/flyer.html" 2>/dev/null
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=582,816 --force-device-scale-factor=4 --screenshot="$OUT-preview.png" "file://$PWD/flyer.html" 2>/dev/null
