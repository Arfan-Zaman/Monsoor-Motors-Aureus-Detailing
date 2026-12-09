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

from docx.shared import Cm
CH = os.path.join(HERE, "charts")
def pic(name, w=17.0, after=6):
    p = d.add_paragraph(); p.add_run().add_picture(os.path.join(CH, name), width=Cm(w))
    p.paragraph_format.space_after = Pt(after)

add("10 December 2026", after=2)
add("To: Mohammod A Monsor, Director  ·  From: Md Arfan Uz Zaman, CEO – AI, Digital Marketing & Business Development", size=9)
p = add("28-Day Progress Report", after=2, size=19, bold=True); p.runs[0].font.color.rgb = NAVY
add("Monsoor Motors and Aureus Detailing · 11 November to 8 December 2026, against the 28 days before", after=8)

pic("tiles.png", after=4)
add("Monsoor Motors Facebook page. 988 followers: 86% in Australia and 73.5% in Perth.", size=9, after=8)
pic("daily.png", after=2)
pic("compare.png", after=4)
bullets([
    "Views grew about five times, from 9,153 to 47,147. Interactions grew from 58 to 709.",
    "Page visits nearly doubled and new follows more than doubled, from 17 to 40.",
    "Link clicks to the website dipped from 51 to 44. The new website is the fix for this.",
])

h("What our audience responds to", new_page=True)
pic("top.png", after=2)
bullets([
    "People on camera win.||Six of the top eight posts show staff, a customer or the owner.",
    "Questions get replies.||\"Black or pearl white?\" and \"Can you get finance on a used car?\" were shared 8 and 11 times.",
    "Plain listings lose.||\"For sale\" videos with a feature list had the fewest views (39 to 196).",
    "Who is watching:||about 90% men, and the largest age group is 25 to 34.",
])

h("Published on the Monsoor Facebook page, 15 November to 10 December")
table([
    ["Date", "Post", "Type", "Views", "Interactions"],
    ["15 Nov", "Two photo posts with contact details", "Photo", "1,635", "25"],
    ["18 Nov", "\"Something new from Monsoor Motors\" announcement", "Text", "633", "13"],
    ["20 Nov", "Looking for a Mercedes-Benz in Perth?", "Reel", "5,795", "142"],
    ["21 Nov", "Guest visit to the yard", "Reel", "1,344", "39"],
    ["23 Nov", "Monsoor Motors in GTA World, teaser", "Reel", "1,669", "43"],
    ["23 Nov", "Untitled reel", "Reel", "583", "7"],
    ["25 Nov", "Servo skit: \"Tag the mate\"", "Reel", "899", "16"],
    ["26 Nov", "Two C-HR hybrids inbound", "Reel", "1,818", "29"],
    ["29 Nov", "Can you get finance on a used car?", "Reel", "1,888", "29"],
    ["1 Dec", "How to read a Japanese auction sheet", "Reel", "754", "9"],
    ["4 Dec", "Caught admiring the C-HR Hybrid", "Reel", "2,761", "22"],
    ["4 Dec", "\"Something new\" reel", "Reel", "240", "4"],
    ["5 Dec", "Used cars in Perth: \"Send it to your friends\"", "Reel", "329", "3"],
    ["5 Dec", "Thank you for your interest (C-HR)", "Reel", "415", "9"],
    ["7 Dec", "Thinking of selling your car?", "Reel", "1,322", "10"],
    ["8 Dec", "Perth trade course community post", "Photo", "1,236", "13"],
    ["9 Dec", "Wheelchair accessible Toyota HiAce", "Reel", "218", "3"],
    ["9 Dec", "2025 MG ZS Vibe", "Reel", "59", "4"],
], [Cm(1.8), Cm(8.2), Cm(1.6), Cm(2.0), Cm(2.6)])
add("19 posts in 25 days (15 reels, 3 photo posts, 1 text post) with 23,598 views and 421 interactions so far, plus 12 stories. "
    "Figures read on 10 December; the newest posts are still gaining views.", size=9)

h("Monsoor Motors on Google: what changed", new_page=True)
table([
    ["Item", "11 November", "10 December"],
    ["Star rating", "5.0", "5.0"],
    ["Reviews", "34", "36"],
    ["Reviews with an owner reply", "9", "12"],
    ["Photos on the listing", "3", "7"],
    ["Business description", "6 words: \"Buy, Sale & Trade of Used cars\"", "New full description, live on Google Search under \"From Monsoor Motors\""],
    ["Phone number", "0434 137 393", "0434 137 393, same as our posts and print"],
], [Cm(5.0), Cm(5.4), Cm(5.8)])
bullets([
    "What is better now:||two new five-star reviews, three more reviews answered, more than double the photos (the newest added in the last week), and a full description live on Google Search that names Victoria Park, used cars and Japanese hybrid imports. An appointments link to our website also shows on the profile.",
    "Next week:||we add weekly Updates (posts), products and services, and a second category, \"Used car dealer\".",
    "Before we started:||the profile had 347 views, 46 calls and 88 website clicks in October. Views and calls for the last 28 days could not be read from this login.",
])

h("Other channels")
table([
    ["Channel", "11 Nov", "10 Dec", "Status"],
    ["Aureus on Google", "Not verified", "Listed on Maps", "No reviews yet"],
    ["Monsoor YouTube", "No activity", "Channel set up", "No videos yet"],
    ["Monsoor LinkedIn", "No page", "Page live, 1 follower", "2 posts prepared"],
    ["Monsoor Instagram", "Not created", "Created 18 Nov", "Profile not loading"],
    ["Aureus Instagram", "Not created", "1 post, 0 followers", "New"],
], [Cm(5.2), Cm(3.2), Cm(4.2), Cm(3.4)])
add("Instagram is not yet linked to the Facebook page, so it has no insight numbers.", size=9)

h("What is done already", new_page=True)
bullets([
    "Monsoor social content:||8 happy-customer posts; sale sets for the Mercedes ML300, Kluger, Lexus, Elantra, Mazda 3, HiAce, MG ZS and Outlander; the C-HR \"1 booked, 2 left\" post; 2 LinkedIn posts.",
    "Monsoor video:||C-HR hybrid reels, the finance reel, the \"We buy cars\" yard reel, the first Car Smarts buyer-education episode, the PPSR skit and the CEO intro film with its teaser.",
    "Monsoor brand and print:||Facebook cover, the 602 × 207 cm display board with a print-ready file, and A5 and A4 flyers.",
    "Aureus Detailing:||new Facebook page, covers, launch ad and brand reels, A-frame sign, two flyers, tax invoice template, a wash-bay studio plan with a budget, and ten finished posts (four reels, the rest statics and carousels).",
    "Website and SEO:||SEO audit, two service-page drafts (Japanese import cars Perth, sell my car Perth), a Perth used-car keyword list and blog post, and the developer brief for the Aureus website.",
    "Aureus website:||live with detailed SEO set-up, plus an admin dashboard for booking management and enquiries.",
    "Search and email:||applied for a business account to start AEO (being found in AI search), and created the official Monsoor Motors email.",
    "Planning and systems:||a four-week social calendar for both brands, a Meta ad plan with seven scripts for hybrid imports, a playbook and daily log, and about 50 reusable scripts so repeat work is faster.",
])
add("Team", after=3, bold=True)
bullets([
    "SEO and ads specialist (from 27 November):||set up the Monsoor YouTube channel and LinkedIn pages for both brands; published three Monsoor reels, three Aureus Facebook posts, one Instagram reel and one LinkedIn post; updated the Google Business Profile. Researched the top competitors' keywords and the Perth market, and wrote the Monsoor Motors blog from that research; it goes live when the new website is ready. The Aureus Detailing blog and content are finished and will be published now that the site became ready for SEO on 9 December.",
    "Website developer:||the Aureus Detailing website is built and set up for search engines. The new Monsoor Motors website is due on Wednesday 16 December 2026.",
])

h("Where we focus next")
bullets([
    "Staff-led yard videos.||Three a week, filmed on a phone in the yard. This is the format Perth viewers watch and share.",
    "Followers and comments.||One question post a week and a same-day reply to every comment, to turn viewers into followers.",
    "The new website.||Launch on 16 December, then point every post and profile to it to lift link clicks. Publish the two service pages.",
    "YouTube and LinkedIn.||Upload the finished reels as YouTube Shorts and publish the two prepared LinkedIn posts, then one post a week on each.",
    "Google profile.||Next week: weekly Updates, products and services, and a second category.",
    "CRM for Monsoor Motors.||We are planning a customer system to track every enquiry, follow-up and sale in one place.",
    "Instagram.||Get the Monsoor profile working and linked to the Facebook page so every reel goes to both.",
    "Aureus Detailing.||Schedule the ten finished posts and start collecting Google reviews.",
])

add("Kind regards,", after=8).paragraph_format.space_before = Pt(8)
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
