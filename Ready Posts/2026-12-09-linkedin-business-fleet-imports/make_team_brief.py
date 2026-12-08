"""Team brief for the LinkedIn business-fleet post: Monsoor letterhead + image + caption, Word then PDF."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAVY, ORANGE = RGBColor(0x0F, 0x27, 0x47), RGBColor(0xFF, 0x5F, 0x15)

d = Document(os.path.join(ROOT, "Brand Kit", "05 Documents", "Monsoor-Letterhead.docx"))
body = d.element.body
for p in list(d.paragraphs):
    body.remove(p._element)

def para(text="", size=10.5, bold=False, color=NAVY, after=4, align=None):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if align: p.alignment = align
    r = p.add_run(text); r.font.name = "Montserrat"; r.font.size = Pt(size); r.bold = bold; r.font.color.rgb = color
    return p

para("LINKEDIN POST  ·  TEAM BRIEF", 9, True, ORANGE, 2)
para("Work vehicles, imported for your business", 18, True, NAVY, 6)
para("Where: Monsoor Motors LinkedIn page (share from Arfan's profile too)", 9.5)
para("When: Tue–Thu, 7:30–9 am or 12–1 pm Perth", 9.5)
para("How: attach the image below, paste the caption from page 2 exactly as written", 9.5, after=10)
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run().add_picture(os.path.join(HERE, "LinkedIn-Business-Fleet-Imports-1080x1350.png"), height=Cm(17.5))
para("Image file: LinkedIn-Business-Fleet-Imports-1080x1350.png (in the same folder)", 8.5, color=RGBColor(0x55, 0x60, 0x70), align=WD_ALIGN_PARAGRAPH.CENTER)

d.add_page_break()
para("CAPTION  ·  COPY AND PASTE", 9, True, ORANGE, 8)
heads = {"1.", "2.", "3.", "4.", "5."}
for line in open(os.path.join(HERE, "caption_linkedin.txt")).read().strip().split("\n"):
    is_head = line[:2] in heads or line.startswith("Thinking of importing")
    para(line, 9.5 if line else 4, bold=is_head, after=2)

para("", after=6)
para("BEFORE POSTING", 9, True, ORANGE, 4)
for s in ("Confirm with the compliance workshop that the HiAce Van, HiAce Commuter and Alphard variants are SEVS-eligible. If one isn't, remove it from the image and caption.",
          "Confirm finance and warranty are both offered on imported vehicles.",
          "Do not add prices, savings or delivery times. None are confirmed (Australian Consumer Law)."):
    para("•  " + s, 9.5, after=3)

for sec in d.sections:
    for p in sec.footer.paragraphs + sec.header.paragraphs:
        for r in p.runs:
            if "[ABN]" in r.text: r.text = r.text.replace("[ABN]", "31 695 324 193")
out = os.path.join(HERE, "LinkedIn-Business-Fleet-Imports-Team-Brief.docx")
d.save(out); print("wrote", out)
