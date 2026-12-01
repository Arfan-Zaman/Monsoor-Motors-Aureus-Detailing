"""Build the Monsoor Motors subscription purchase list on the brand letterhead.

Usage:  /opt/miniconda3/bin/python -I Tools/make_purchase_list.py
Then:   Tools/docx_to_pdf.sh "Purchases/<file>.docx"

To add a purchase, add a line to ITEMS and change DOC_DATE / OUT.
"""
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "Brand Kit/05 Documents/Monsoor-Letterhead.docx"
OUT = ROOT / "Purchases/Monsoor-Motors-Subscription-Purchase-List-Dec-2026.docx"

DOC_DATE = "1 December 2026"
ABN = "31 695 324 193"
USD_TO_AUD = 1.5025  # mid-market rate on DOC_DATE; update when the list is rebuilt

# (item, provider, plan, billing, what it is used for, price in USD, next renewal)
ITEMS = [
    ("Higgsfield", "Higgsfield AI", "Ultra", "Monthly",
     "AI video and image generation for reels, ads and social posts. "
     "Includes 3,000 credits each month.", 129.00, "about 20 Dec 2026"),
    ("Claude", "Anthropic", "Max 5x", "Monthly",
     "AI assistant for marketing content, documents, website work and "
     "day-to-day business tasks.", 100.00, "about 15 Dec 2026"),
]

NAVY = RGBColor(0x0F, 0x27, 0x47)
ORANGE = RGBColor(0xFF, 0x5F, 0x15)
GREY = RGBColor(0x5B, 0x66, 0x75)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Montserrat"


def run(par, text, size=10, bold=False, color=NAVY):
    r = par.add_run(text)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return r


def para(doc_or_cell, text="", size=10, bold=False, color=NAVY, before=0, after=6,
         align=None):
    p = doc_or_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if align is not None:
        p.alignment = align
    if text:
        run(p, text, size, bold, color)
    return p


def shade(cell, hex_fill):
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def borders(table, color="D5DAE1"):
    tblPr = table._element.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single" if edge in ("top", "bottom", "insideH") else "nil")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def margins(cell, top=90, bottom=90, left=110, right=110):
    tcPr = cell._element.get_or_add_tcPr()
    m = OxmlElement("w:tcMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        m.append(e)
    tcPr.append(m)


def cell_text(cell, text, size=9.5, bold=False, color=NAVY, align=None):
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    if align is not None:
        p.alignment = align
    run(p, text, size, bold, color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    margins(cell)
    return p


def set_widths(table, widths_cm):
    table.autofit = False
    for row in table.rows:
        for cell, w in zip(row.cells, widths_cm):
            cell.width = Cm(w)


def rule(doc, color="FF5F15", size=12):
    p = para(doc, after=10)
    pPr = p._element.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single")
    e.set(qn("w:sz"), str(size))
    e.set(qn("w:space"), "1")
    e.set(qn("w:color"), color)
    bdr.append(e)
    pPr.append(bdr)
    return p


def main():
    doc = Document(str(TEMPLATE))

    # footer: fill in the ABN placeholder
    for p in doc.sections[0].footer.paragraphs:
        for r in p.runs:
            if "[ABN]" in r.text:
                r.text = r.text.replace("[ABN]", ABN)

    # clear the letter placeholders, keep the section settings
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)

    para(doc, "SUBSCRIPTION PURCHASE LIST", 18, True, NAVY, after=2)
    para(doc, "Software subscriptions purchased for Monsoor Motors Pty Ltd", 10, False,
         GREY, after=0)
    rule(doc)

    # details block
    info = doc.add_table(rows=2, cols=4)
    info.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders(info)
    rows = [
        ("Prepared for", "Mohammod A Monsor\nSole Director and Owner",
         "Date", DOC_DATE),
        ("Prepared by", "Md Arfan Uz Zaman\nCEO – AI, Digital Marketing & Business Development",
         "Business", "Monsoor Motors Pty Ltd\nABN " + ABN),
    ]
    for r, vals in zip(info.rows, rows):
        for i, (c, v) in enumerate(zip(r.cells, vals)):
            label = i % 2 == 0
            if label:
                shade(c, "F3F5F8")
            lines = v.split("\n")
            cell_text(c, lines[0], 9 if label else 9.5, label or True, GREY if label else NAVY)
            for extra in lines[1:]:
                p = c.add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                run(p, extra, 8.5, False, GREY)
    set_widths(info, [2.6, 7.2, 2.2, 5.4])

    para(doc, "WHAT WE PURCHASED", 9, True, ORANGE, before=18, after=6)

    t = doc.add_table(rows=1, cols=5)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders(t)
    widths = [0.9, 3.0, 4.6, 5.6, 3.3]
    heads = ["#", "Item", "Plan", "Used for", "Price per month (AUD)"]
    for i, (c, h) in enumerate(zip(t.rows[0].cells, heads)):
        shade(c, "0F2747")
        cell_text(c, h, 9, True, WHITE,
                  WD_ALIGN_PARAGRAPH.RIGHT if i == 4 else None)

    total = 0.0
    total_aud = 0.0
    for n, (item, provider, plan, billing, use, price, renews) in enumerate(ITEMS, 1):
        cells = t.add_row().cells
        cell_text(cells[0], str(n), 9.5, False, GREY)
        cell_text(cells[1], item, 10, True)
        p = cells[1].add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        run(p, provider, 8.5, False, GREY)
        cell_text(cells[2], plan, 10, True)
        p = cells[2].add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        run(p, billing + " billing", 8.5, False, GREY)
        p = cells[2].add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        run(p, "Renews: " + renews, 8.5, False, GREY)
        cell_text(cells[3], use, 9, False, NAVY)
        aud = round(price * USD_TO_AUD, 2)
        cell_text(cells[4], f"A${aud:,.2f}", 10, True, NAVY, WD_ALIGN_PARAGRAPH.RIGHT)
        p = cells[4].add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run(p, f"US${price:,.2f}", 8.5, False, GREY)
        total += price
        total_aud += aud

    cells = t.add_row().cells
    merged = cells[0].merge(cells[3])
    shade(merged, "F3F5F8")
    shade(cells[4], "F3F5F8")
    cell_text(merged, "Total per month", 10, True, NAVY, WD_ALIGN_PARAGRAPH.RIGHT)
    cell_text(cells[4], f"A${total_aud:,.2f}", 11, True, ORANGE, WD_ALIGN_PARAGRAPH.RIGHT)
    p = cells[4].add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run(p, f"US${total:,.2f}", 8.5, False, GREY)
    set_widths(t, widths)

    para(doc, "NOTES", 9, True, ORANGE, before=18, after=6)
    notes = [
        "Prices are the official list prices for each plan, checked on " + DOC_DATE + ".",
        f"Australian dollar amounts are converted from the US dollar prices at "
        f"1 USD = {USD_TO_AUD:.4f} AUD, the rate on " + DOC_DATE + ", and are approximate.",
        "Both plans are charged in US dollars. The amount on the bank statement depends "
        "on the bank's exchange rate on the day, and may include GST or a card fee.",
        "Both plans renew automatically each month until cancelled. They can be "
        "cancelled at any time.",
    ]
    for n in notes:
        p = para(doc, after=4)
        p.paragraph_format.left_indent = Cm(0.45)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        run(p, "•  ", 9.5, True, ORANGE)
        run(p, n, 9.5, False, NAVY)

    para(doc, "Kind regards,", 10, before=20, after=22)
    para(doc, "Md Arfan Uz Zaman", 10, True, after=0)
    para(doc, "CEO – AI, Digital Marketing & Business Development", 9, False, GREY, after=0)
    para(doc, "Monsoor Motors Pty Ltd", 9, False, GREY, after=0)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    print("Saved", OUT)


if __name__ == "__main__":
    main()
