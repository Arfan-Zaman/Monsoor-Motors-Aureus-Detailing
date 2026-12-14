"""Build the fortnightly contractor invoice (Word) for work done for Monsoor Motors Pty Ltd.

Personal details (name, ABN, address, email, rate, bank) are NOT in this script.
They are read from a private JSON file kept in HR/ (never in git).

Usage:
  /opt/miniconda3/bin/python -I Tools/make_contractor_invoice.py \
      --details "HR/Invoices/contractor-details.json" \
      --number 1 --start 2026-11-16 \
      --hours 8 8 \
      --work "Week 1 work summary" "Week 2 work summary" \
      --out "HR/Invoices"
Then export the PDF:  Tools/docx_to_pdf.sh "HR/Invoices/<file>.docx"
"""
import argparse
import json
from datetime import date, timedelta
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

NAVY = RGBColor(0x0F, 0x27, 0x47)
GREY = RGBColor(0x5B, 0x65, 0x73)
FONT = "Montserrat"

CLIENT = [
    "Monsoor Motors Pty Ltd",
    "ABN 31 695 324 193",
    "530 Albany Highway, Victoria Park WA 6100",
    "Attention: Mohammod A Monsor, Director and Owner",
    "info@monsoormotors.com.au",
]


def d(x):  # 16 Nov 2026
    return f"{x.day} {x.strftime('%b %Y')}"


def span(a, b):  # 16 to 29 Nov 2026 when both days share a month
    if (a.year, a.month) == (b.year, b.month):
        return f"{a.day} to {d(b)}"
    return f"{d(a)} to {d(b)}"


def run(par, text, size=10, bold=False, colour=None):
    r = par.add_run(text)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    r.font.size = Pt(size)
    r.font.bold = bold
    if colour is not None:
        r.font.color.rgb = colour
    return r


def para(container, text="", size=10, bold=False, colour=None, align=None, after=2):
    p = container.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    if align is not None:
        p.alignment = align
    if text:
        run(p, text, size, bold, colour)
    return p


def cell_text(cell, text, size=10, bold=False, colour=None, align=None):
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    if align is not None:
        p.alignment = align
    run(p, text, size, bold, colour)


def shade(cell, hex_fill):
    tc = cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc.append(shd)


def borders(table, colour="D5DAE1", inside=True):
    tblPr = table._element.tblPr
    b = OxmlElement("w:tblBorders")
    edges = ["top", "bottom"] + (["insideH"] if inside else [])
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single" if edge in edges else "nil")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), colour)
        b.append(el)
    tblPr.append(b)


def widths(table, cms):
    table.autofit = False
    for row in table.rows:
        for cell, w in zip(row.cells, cms):
            cell.width = Cm(w)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--details", required=True)
    ap.add_argument("--number", type=int, required=True)
    ap.add_argument("--start", required=True, help="first day of the fortnight, YYYY-MM-DD")
    ap.add_argument("--hours", type=float, nargs=2, required=True, metavar=("WEEK1", "WEEK2"))
    ap.add_argument("--work", nargs=2, required=True, metavar=("WEEK1", "WEEK2"))
    ap.add_argument("--issued", help="invoice date, YYYY-MM-DD (default: today)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    me = json.loads(Path(a.details).read_text())
    rate = float(me["rate"])
    start = date.fromisoformat(a.start)
    end = start + timedelta(days=13)
    issued = date.fromisoformat(a.issued) if a.issued else date.today()
    due = issued + timedelta(days=14)
    inv = f"INV-{a.number:04d}"
    weeks = [(start, start + timedelta(days=6)), (start + timedelta(days=7), end)]
    total_h = sum(a.hours)
    total = total_h * rate

    def hrs(h):
        return f"{h:g}"

    def money(x):
        return f"${x:,.2f}"

    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2)
    s.top_margin, s.bottom_margin = Cm(1.2), Cm(1.2)
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = Pt(10)

    # Top: who the invoice is from, and the word INVOICE
    top = doc.add_table(rows=1, cols=2)
    widths(top, [10.5, 6.5])
    left, right = top.rows[0].cells
    cell_text(left, me["name"], 15, True, NAVY)
    for line in [f"ABN {me['abn']}", me["address_line1"], me["address_line2"], me["email"], me.get("phone")]:
        if not line:
            continue
        para(left, line, 9.5, colour=GREY, after=1)
    cell_text(right, "INVOICE", 24, True, NAVY, WD_ALIGN_PARAGRAPH.RIGHT)
    para(right, inv, 11, True, GREY, WD_ALIGN_PARAGRAPH.RIGHT)

    para(doc, after=4)

    # Bill to + invoice facts
    mid = doc.add_table(rows=1, cols=2)
    widths(mid, [9.5, 7.5])
    left, right = mid.rows[0].cells
    cell_text(left, "BILL TO", 8.5, True, GREY)
    para(left, CLIENT[0], 11, True, NAVY, after=1)
    for line in CLIENT[1:]:
        para(left, line, 9.5, after=1)
    facts = right.add_table(rows=4, cols=2)
    widths(facts, [3.4, 4.1])
    for row, (k, v) in zip(facts.rows, [
        ("Invoice date", d(issued)),
        ("Work period", span(start, end)),
        ("Payment due", d(due)),
        ("Terms", "14 days"),
    ]):
        cell_text(row.cells[0], k, 9.5, colour=GREY)
        cell_text(row.cells[1], v, 9.5, True, align=WD_ALIGN_PARAGRAPH.RIGHT)
    right._element.remove(right.paragraphs[0]._element)
    para(right, after=0)

    para(doc, after=2)

    # Work lines
    t = doc.add_table(rows=1, cols=4)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cols = [10.2, 1.6, 2.2, 3.0]
    head = ["Description of work", "Hours", "Rate", "Amount (AUD)"]
    for i, (c, h) in enumerate(zip(t.rows[0].cells, head)):
        shade(c, "0F2747")
        cell_text(c, h, 9, True, RGBColor(0xFF, 0xFF, 0xFF),
                  None if i == 0 else WD_ALIGN_PARAGRAPH.RIGHT)
    for n, ((w0, w1), h, work) in enumerate(zip(weeks, a.hours, a.work), 1):
        c = t.add_row().cells
        cell_text(c[0], f"Week {n}: {span(w0, w1)}", 10, True, NAVY)
        para(c[0], work, 8.5, colour=GREY, after=4)
        cell_text(c[1], hrs(h), 10, align=WD_ALIGN_PARAGRAPH.RIGHT)
        cell_text(c[2], f"{money(rate)}/hr", 10, align=WD_ALIGN_PARAGRAPH.RIGHT)
        cell_text(c[3], money(h * rate), 10, align=WD_ALIGN_PARAGRAPH.RIGHT)
    widths(t, cols)
    borders(t)

    para(doc, after=4)

    # Totals
    tot = doc.add_table(rows=3, cols=2)
    tot.alignment = WD_TABLE_ALIGNMENT.RIGHT
    rows = [
        ("Total hours for the fortnight", f"{hrs(total_h)} hours"),
        ("GST", "Not applicable"),
        ("TOTAL DUE (AUD)", money(total)),
    ]
    for i, (row, (k, v)) in enumerate(zip(tot.rows, rows)):
        last = i == 2
        if last:
            shade(row.cells[0], "EEF1F5")
            shade(row.cells[1], "EEF1F5")
        cell_text(row.cells[0], k, 11 if last else 10, last, NAVY if last else None)
        cell_text(row.cells[1], v, 12 if last else 10, True, NAVY if last else None,
                  WD_ALIGN_PARAGRAPH.RIGHT)
    widths(tot, [5.6, 3.4])
    borders(tot)

    para(doc, after=2)
    para(doc, "No GST has been charged. The supplier is not registered for GST.", 9, colour=GREY, after=8)

    # Payment
    para(doc, "HOW TO PAY", 8.5, True, GREY, after=4)
    bank = me.get("bank", {})
    lines = [
        ("Account name", bank.get("account_name") or me["name"]),
        ("BSB", bank.get("bsb") or "______ - ______"),
        ("Account number", bank.get("account_number") or "____________________"),
    ]
    if bank.get("payid"):
        lines.append(("PayID (mobile)", bank["payid"]))
    lines.append(("Reference", inv))
    pay = doc.add_table(rows=len(lines), cols=2)
    for row, (k, v) in zip(pay.rows, lines):
        cell_text(row.cells[0], k, 9.5, colour=GREY)
        cell_text(row.cells[1], v, 10, True)
    widths(pay, [3.6, 8.0])
    para(doc, after=3)
    para(doc, f"Please pay by bank transfer by {d(due)}. Thank you.", 10)

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    name = f"Invoice-{inv}-{me['name'].replace(' ', '-')}-{start.strftime('%d-%b')}-to-{end.strftime('%d-%b-%Y')}.docx"
    doc.save(out / name)
    print(out / name)


if __name__ == "__main__":
    main()
