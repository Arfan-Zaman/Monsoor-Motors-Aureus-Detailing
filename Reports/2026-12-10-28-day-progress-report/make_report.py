"""28-day progress report on the Monsoor letterhead.
Run from the repo root: /opt/miniconda3/bin/python -I "Reports/2026-12-10-28-day-progress-report/make_report.py"
Then Tools/docx_to_pdf.sh on the .docx. Facebook figures: Meta Business Suite, read 10 Dec 2026."""
import os, docx
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Monsoor-28-Day-Progress-Report.docx")
NAVY = RGBColor(0x0F, 0x27, 0x47)
d = docx.Document("Brand Kit/05 Documents/Monsoor-Letterhead.docx")
body = d.element.body
for p in list(d.paragraphs):
    body.remove(p._element)
sect = body[-1]

def add(text="", lead=None, after=6, size=None, bold=False):
    p = d.add_paragraph()
    if lead:
        p.add_run(lead).bold = True
    r = p.add_run(text); r.bold = bold
    if size:
        for r in p.runs: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(after)
    return p

def h(text, new_page=False):
    p = add(text, after=4, size=12.5, bold=True)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.page_break_before = new_page

def bullets(items):
    for it in items:
        lead, sep, rest = it.partition("||")
        p = add(rest if sep else lead, lead=("•  " + lead + " ") if sep else "•  ", after=2)
        p.paragraph_format.left_indent = Pt(14)
        p.paragraph_format.first_line_indent = Pt(-14)

def table(rows, widths):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + e)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:color"), "C9CED6")
        b.append(el)
    tblPr.append(b)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.width = widths[j]
            p = c.paragraphs[0]; r = p.add_run(val); r.font.size = Pt(9.5)
            p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2)
            if i == 0:
                r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
                sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "0F2747")
                c._tc.get_or_add_tcPr().append(sh)
            elif j == 0:
                r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(2)

add("10 December 2026")
add("To: Mohammod A Monsor, Director", after=2)
add("From: Md Arfan Uz Zaman, CEO – AI, Digital Marketing & Business Development")
p = add("28-Day Progress Report", after=2, size=17, bold=True); p.runs[0].font.color.rgb = NAVY
add("Monsoor Motors and Aureus Detailing · 11 November to 8 December 2026", after=8)

h("Summary")
bullets([
    "Facebook views on the Monsoor Motors page rose from about 9,150 to about 47,150 against the 28 days before (up 415%).",
    "People who interacted with our posts rose from 58 to 709. New followers rose from 17 to 40. The page now has 988 followers, 86% in Australia.",
    "Link clicks to the website fell slightly, from 51 to 44.",
    "The team grew: an SEO and ads specialist started on 27 November, and a developer built the Aureus Detailing website. The new Monsoor Motors website is due on Wednesday 16 December.",
    "Aureus Detailing now has its own brand, signage, flyers, Facebook page and ten finished posts ready to schedule.",
])

h("Monsoor Motors Facebook page: last 28 days against the previous 28")
from docx.shared import Cm
table([
    ["Measure", "14 Oct – 10 Nov", "11 Nov – 8 Dec", "Change"],
    ["Views", "9,153", "47,147", "+415%"],
    ["Viewers (people who saw us)", "about 2,300", "about 10,600", "+357%"],
    ["Content interactions", "58", "709", "+1,122%"],
    ["Page visits", "1,371", "2,681", "+96%"],
    ["New follows", "17", "40", "+135%"],
    ["Link clicks", "51", "44", "–14%"],
], [Cm(6.2), Cm(3.6), Cm(3.6), Cm(2.6)])
bullets([
    "Best post:||the Mercedes-Benz reel on 20 November, with 5,795 views, 142 interactions and 27 shares.",
    "What works:||videos with staff or customers on camera, and posts that ask a question. Plain \"for sale\" listings get the fewest views.",
    "Audience:||73.5% of followers are in Perth. About 90% are men, and the largest age group is 25 to 34.",
    "For context:||August 2026 is still the highest month this year (about 59,000 views). I could not confirm from the page whether any views in either period came from paid ads.",
])

h("Other channels")
table([
    ["Channel", "11 Nov", "10 Dec", "Note"],
    ["Monsoor on Google: rating", "5.0", "5.0", "Held"],
    ["Monsoor on Google: reviews", "34", "36", "+2"],
    ["Aureus on Google", "Not verified", "Listed on Maps", "No reviews yet"],
    ["Monsoor YouTube", "No activity", "Channel set up", "No videos yet"],
    ["Monsoor LinkedIn", "No page", "Page live, 1 follower", "2 posts prepared"],
    ["Monsoor Instagram", "Not created", "Created 18 Nov", "Profile not loading"],
    ["Aureus Instagram", "Not created", "1 post, 0 followers", "New"],
], [Cm(5.2), Cm(3.2), Cm(4.2), Cm(3.4)])
bullets([
    "YouTube:||the Monsoor Motors channel is set up and linked to the Facebook page. Nothing has been published on it yet.",
    "LinkedIn:||the Monsoor Motors company page is live under \"Used Cars and Japanese Hybrid Imports Perth\". Two posts (business fleet imports, and who we are) are written and designed but not yet published.",
    "Instagram:||it is not linked to the Facebook page in Meta Business Suite, so there are no insight numbers. The @monsoor.motors profile was not loading when checked on 10 December.",
    "Google:||views and calls for the period could not be read from this login. In October the Monsoor profile had 347 views and 46 calls.",
])

h("Work delivered in the period")
bullets([
    "Monsoor social content:||8 happy-customer posts; sale sets for the Mercedes ML300, Kluger, Lexus, Elantra, Mazda 3, HiAce, MG ZS and Outlander; the C-HR \"1 booked, 2 left\" post; 2 LinkedIn posts.",
    "Monsoor video:||C-HR hybrid reels, the finance reel, the \"We buy cars\" yard reel, the first Car Smarts buyer-education episode, the PPSR skit and the CEO intro film with its teaser.",
    "Monsoor brand and print:||Facebook cover, the 602 × 207 cm display board with a print-ready file, and A5 and A4 flyers. Instagram @monsoor.motors was created on 18 November.",
    "Aureus Detailing:||new Facebook page (18 November), covers, launch ad and brand reels, A-frame sign, two flyers, tax invoice template, a wash-bay studio plan with a budget, and ten posts (four reels, the rest statics and carousels).",
    "Website and SEO:||SEO audit, two service-page drafts (Japanese import cars Perth, sell my car Perth), a Perth used-car keyword list and blog post, and the developer brief for the Aureus website.",
    "Planning and systems:||a four-week social calendar for both brands, a Meta ad plan with seven scripts for hybrid imports, a playbook and daily log, and about 50 reusable scripts so repeat work is faster.",
])

h("Team and partners")
add("SEO and ads specialist (started 27 November). ", after=3).runs[0].bold = True
bullets([
    "YouTube channel set up for Monsoor Motors. No videos are on it yet.",
    "Aureus Detailing: three Facebook posts, one Instagram reel and one LinkedIn post published. LinkedIn company pages opened for both brands.",
    "Monsoor Motors: three Facebook reels published. Google Business Profile updated.",
    "Keyword research for both brands is in progress.",
        "Still open: the Aureus Instagram account shows as suspended and needs verifying, and the Monsoor Instagram is not yet verified.",
])
add("Website developer. ", after=3).runs[0].bold = True
bullets([
    "The Aureus Detailing website is built and set up for search engines.",
    "The new Monsoor Motors website is in progress and due on Wednesday 16 December 2026.",
])

add("")
add("Kind regards,", after=14)
add("Md Arfan Uz Zaman", after=0, bold=True)
add("CEO – AI, Digital Marketing & Business Development, Monsoor Motors", after=6)
p = add("Sources: Meta Business Suite insights for the Monsoor Motors page (read 10 December 2026, dates in Pacific Time), "
        "the specialist's update report of 9 December, and the project daily log and file history.", size=8.5)

body.remove(sect); body.append(sect)
for s_ in d.sections:
    for p in s_.footer.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[ABN]", "31 695 324 193")
d.save(OUT); print("Saved", OUT)
