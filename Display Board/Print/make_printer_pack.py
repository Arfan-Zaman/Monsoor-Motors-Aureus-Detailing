"""Join the A4 printer spec page and the full-size CMYK artwork page into one PDF.
The artwork page is scaled to exactly 6020 x 2070 mm and marked /UserUnit 10 (normal PDF pages stop at 5080 mm).
Usage: python -I make_printer_pack.py spec.pdf art.pdf out.pdf"""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, FloatObject
spec, art, out = sys.argv[1:4]
MM = 72 / 25.4 / 10                       # PDF points per mm, with UserUnit 10
w = PdfWriter(); w.add_page(PdfReader(spec).pages[0])
p = w.add_page(PdfReader(art).pages[0]); p.scale_to(6020 * MM, 2070 * MM); p[NameObject('/UserUnit')] = FloatObject(10)
w.add_metadata({'/Title': 'Monsoor Motors outdoor banner 6020 x 2070 mm: print instructions and full-size artwork',
                '/Author': 'Monsoor Motors Pty Ltd', '/Subject': 'Finished size 6020 x 2070 mm, CMYK FOGRA39, 100 dpi at 1:1, no bleed'})
w.write(out)
for i, pg in enumerate(PdfReader(out).pages):
    u = float(pg.get('/UserUnit', 1))
    print('page', i + 1, round(float(pg.mediabox.width) * u / 72 * 25.4, 1), 'x', round(float(pg.mediabox.height) * u / 72 * 25.4, 1), 'mm')
