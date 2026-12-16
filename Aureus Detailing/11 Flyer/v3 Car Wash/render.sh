#!/bin/zsh
# Rebuild the A5 v3 car wash flyer: print PDF (A5 trim, 3 mm+ bleed, TrimBox/BleedBox set) and a preview JPG from flyer.html
cd "$(dirname "$0")"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
P="Aureus-Flyer-A5-Car-Wash-v3-PRINT-3mm-bleed.pdf"
"$C" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf="$P" "file://$PWD/flyer.html" 2>/dev/null
# Trim = A5 (148 x 210 mm) placed 3 mm in from the top-left; bleed = 3 mm round the trim.
/opt/miniconda3/bin/python -I - "$P" <<'EOF'
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
mm = 72 / 25.4
r = PdfReader(sys.argv[1]); w = PdfWriter(clone_from=r)
pg = w.pages[0]; W, H = float(pg.mediabox.width), float(pg.mediabox.height)
tl, tt, tw, th = 3 * mm, 3 * mm, 148 * mm, 210 * mm
trim = [tl, H - tt - th, tl + tw, H - tt]
assert W >= tl + tw + 3 * mm - .01 and trim[1] >= 3 * mm - .01, (W, H)
pg.trimbox = RectangleObject(trim)
pg.bleedbox = RectangleObject([trim[0] - 3 * mm, trim[1] - 3 * mm, trim[2] + 3 * mm, trim[3] + 3 * mm])
w.add_metadata({"/Title": "Aureus Detailing A5 car wash flyer v3 (print)", "/Author": "Aureus Detailing, Monsoor Motors Pty Ltd"})
w.write(sys.argv[1])
EOF
pdfinfo -box "$P" | grep -E "Page size|TrimBox|BleedBox"
pdffonts "$P" | awk 'NR>2 && $0 ~ /Type 3/ {n++} END {print "Type 3 fonts:", n+0}'
pdftoppm -jpeg -r 300 -singlefile "$P" Aureus-Flyer-A5-Car-Wash-v3-preview 2>/dev/null
