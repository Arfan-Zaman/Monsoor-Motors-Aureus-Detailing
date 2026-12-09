"""Work overview and lead generation plan, on the Monsoor letterhead.
Run from repo root: /opt/miniconda3/bin/python -I "Reports/2026-12-10-28-day-progress-report/make_plan.py"; then Tools/docx_to_pdf.sh."""
import os, docx
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__)); CH = os.path.join(HERE, "charts")
OUT = os.path.join(HERE, "Monsoor-Work-Overview-and-Lead-Plan.docx")
NAVY = RGBColor(0x0F, 0x27, 0x47)
d = docx.Document("Brand Kit/05 Documents/Monsoor-Letterhead.docx")
body = d.element.body
for p in list(d.paragraphs): body.remove(p._element)
sect = body[-1]

def add(text="", lead=None, after=6, size=None, bold=False):
    p = d.add_paragraph()
    if lead: p.add_run(lead).bold = True
    r = p.add_run(text); r.bold = bold
    if size:
        for r in p.runs: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(after); return p
def h(text, new_page=False):
    p = add(text, after=4, size=12.5, bold=True)
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.keep_with_next = True
    p.paragraph_format.page_break_before = new_page
def bullets(items):
    for it in items:
        lead, sep, rest = it.partition("||")
        p = add(rest if sep else lead, lead=("•  " + lead + " ") if sep else "•  ", after=2)
        p.paragraph_format.left_indent = Pt(14); p.paragraph_format.first_line_indent = Pt(-14)
def pic(name, w=17.0, after=6):
    p = d.add_paragraph(); p.add_run().add_picture(os.path.join(CH, name), width=Cm(w)); p.paragraph_format.space_after = Pt(after)
def table(rows, widths):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + e); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:color"), "C9CED6"); b.append(el)
    t._tbl.tblPr.append(b)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.width = widths[j]
            p = c.paragraphs[0]; r = p.add_run(val); r.font.size = Pt(9)
            p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2)
            if i == 0:
                r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
                sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "0F2747"); c._tc.get_or_add_tcPr().append(sh)
            elif j == 0: r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(2)

add("10 December 2026", after=2)
add("To: Mohammod A Monsor, Director  ·  From: Md Arfan Uz Zaman, CEO – AI, Digital Marketing & Business Development", size=9)
p = add("Work Overview and Lead Generation Plan", after=2, size=19, bold=True); p.runs[0].font.color.rgb = NAVY
add("Monsoor Motors and Aureus Detailing · first 30 days, and the plan to 30 April 2027", after=8)

h("1. How much content has been made")
pic("content_count.png", after=2)
bullets([
    "88 content projects in 30 days:||53 for Monsoor Motors and 35 for Aureus Detailing. Most projects hold several pieces (a sale set is 8 to 11 images; a reel has 2 to 5 versions).",
    "Monsoor Motors:||12 vehicle sale sets, 8 customer posts, 2 LinkedIn posts, 12 reel and video projects, a display board and 2 flyers, and 10 written pieces (SEO audit, page drafts, blog, ad plan and scripts).",
    "Aureus Detailing:||10 ready posts, 10 reels and films, 3 print pieces, a logo kit and page assets, the website and a studio plan.",
    "Published so far on the Monsoor Facebook page:||19 posts and 12 stories, with 23,598 views.",
])

h("2. Areas I am working on")
table([
    ["Area", "What it covers", "Where it stands"],
    ["Social media content", "Sale posts, customer posts, carousels, captions, calendar", "Running weekly"],
    ["Video", "Reels, staff videos, buyer education, ads", "Running weekly"],
    ["Brand and print", "Covers, flyers, display board, A-frame sign, templates", "Core pieces done"],
    ["Websites", "Aureus site and booking dashboard; new Monsoor site", "Aureus live; Monsoor due 16 Dec"],
    ["Search: SEO and AEO", "Audit, keywords, blogs, service pages, AI search", "Content written; publishes with the site"],
    ["Google Business Profile", "Description, photos, reviews, replies", "Improved; posts and services next week"],
    ["Paid advertising", "Meta ad plan and 7 scripts for hybrid imports", "Planned; starts 15 December"],
    ["Systems", "CRM, official email, playbook, reusable tools", "Email done; CRM in planning"],
    ["Team", "SEO and ads specialist, website developer", "Both active"],
    ["Reporting", "Page analysis, 28-day report, content list", "Done for the first period"],
], [Cm(4.8), Cm(7.0), Cm(4.8)])

h("3. Research carried out", new_page=True)
table([
    ["Date", "Research", "What it told us"],
    ["11 Nov", "Google Business Profile audit", "Only 3 photos, a 6-word description, 9 of 34 reviews answered"],
    ["11 Nov", "Facebook cover rules, posting times, AI labels", "Post between 5 and 8:30 pm Perth; label AI content"],
    ["16 Nov", "SEO audit of the Monsoor website", "The site needed service pages and consistent contact details"],
    ["19 Nov", "Enquiry baseline", "About 4 calls and 6 enquiries a day before the work started"],
    ["24–25 Nov", "Meta ads study for hybrid imports", "Ad plan, 7 scripts and a campaign structure"],
    ["28 Nov", "Review of the current Monsoor website", "8 features for the developer to build"],
    ["5 Dec", "Perth used-car keywords", "Keyword list for blogs and service pages"],
    ["8 Dec", "Detailing content formats", "Show the process step by step; no staged before-and-after"],
    ["9 Dec", "Dealership short-video study", "Staff on camera and reveals beat walkarounds"],
    ["9 Dec", "WA consumer rules for used cars", "Statutory warranty, PPSR and no cooling-off, for buyer education"],
    ["10 Dec", "Facebook page analysis", "86% Australian audience; people-led reels win; follows are low"],
    ["10 Dec", "Channel check: Google, Instagram, YouTube, LinkedIn", "Where each channel stands today"],
    ["Specialist", "Competitor keywords and Perth market", "Basis for the Monsoor and Aureus blogs"],
], [Cm(2.2), Cm(6.6), Cm(7.8)])

h("4. The plan, and when leads are expected", new_page=True)
pic("roadmap.png", after=2)
bullets([
    "Phase 2, to 4 January: launch.||Paid ads start on 15 December as Meta lead ads for hybrid imports, \"we buy cars\" and finance, shown to Perth people. The form opens inside Facebook and Instagram, so the ads can run one day before the new website goes live on 16 December. In the same weeks: tracking for calls, forms and messages, the CRM, the Google profile, Instagram and the blogs.",
    "Market research tools.||Google Keyword Planner shows what Perth buyers search for and how often. Google Trends shows when demand rises and falls. We use both to choose ad keywords, blog topics and the cars to feature.",
    "Phase 3, 5 January to 1 February: build lead flow.||Keep the ads that bring enquiries and stop the ones that do not. Send ad traffic to the new website. Reply to every lead the same day from the CRM. Three yard videos a week feed the ads.",
    "Phase 4, February to April: grow.||Put more budget behind the ads that bring enquiries, publish a blog or service page each week, and collect reviews after every sale and detail.",
])
h("When to expect real leads")
bullets([
    "From 22 to 29 December 2026:||the first leads we can trace to our own ads, one to two weeks after the ads go live on 15 December. Christmas and New Year are usually quieter, so the first full picture comes in the first half of January.",
    "From March to April 2027:||steady leads from Google search. Google's own guidance is that SEO takes four months to a year to show results.",
    "This depends on three things:||the advertising budget and ad account being ready by 15 December, the website going live on 16 December, and the yard team filming each week.",
    "How we will measure it:||leads per week by source, cost per lead, test drives booked and cars sold from those leads. Today enquiries are not tracked to a source, so these dates are estimates, not promises.",
])

add("Kind regards,", after=8).paragraph_format.space_before = Pt(8)
add("Md Arfan Uz Zaman", after=0, bold=True)
add("CEO – AI, Digital Marketing & Business Development, Monsoor Motors", after=4)
add("Sources: project daily log and file history, Meta Business Suite (read 10 December 2026), and the SEO and ads specialist's update.", size=8.5)

body.remove(sect); body.append(sect)
for s_ in d.sections:
    for p in s_.footer.paragraphs:
        for r in p.runs: r.text = r.text.replace("[ABN]", "31 695 324 193")
d.save(OUT); print("Saved", OUT)
