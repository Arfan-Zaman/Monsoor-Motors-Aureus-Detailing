#!/bin/zsh
# Rebuild the A5 flyer print PDF and a preview JPG from flyer.html
cd "$(dirname "$0")"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
P="Aureus-Flyer-A5-10-percent-off-PRINT-3mm-bleed.pdf"
"$C" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf="$P" "file://$PWD/flyer.html" 2>/dev/null
pdfinfo "$P" | grep -E "Pages|Page size"
pdftoppm -jpeg -r 300 -singlefile "$P" Aureus-Flyer-A5-10-percent-off-preview 2>/dev/null
