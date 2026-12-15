"""C-HR pre-booking campaign brief for the ad expert, on the Monsoor letterhead template."""
import sys, copy
import docx
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TPL, OUT = sys.argv[1], sys.argv[2]
NAVY, ORANGE = RGBColor(0x0F, 0x27, 0x47), RGBColor(0xFF, 0x5F, 0x15)

d = docx.Document(TPL)
body = d.element.body
for p in list(d.paragraphs):
    p._element.getparent().remove(p._element)
for t in list(d.tables):
    t._element.getparent().remove(t._element)
for p in d.sections[0].footer.paragraphs:
    for r in p.runs:
        r.text = r.text.replace("[ABN]", "31 695 324 193")
    if "[ABN]" in p.text:  # placeholder split across runs
        t = p.text.replace("[ABN]", "31 695 324 193")
        for r in p.runs[1:]:
            r.text = ""
        p.runs[0].text = t


def para(text="", bold_lead=None, size=10, color=None, space_after=4, italic=False):
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if bold_lead:
        r = p.add_run(bold_lead)
        r.bold = True
        r.font.size = Pt(size)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.italic = italic
    if color:
        r.font.color.rgb = color
    return p


def h(text, lvl=1):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = True
    r.font.size = Pt(14 if lvl == 1 else 11)
    r.font.color.rgb = NAVY if lvl == 1 else ORANGE
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(12 if lvl == 1 else 8)
    p.paragraph_format.space_after = Pt(4)
    return p


def bullets(items, size=10):
    for it in items:
        p = d.add_paragraph(style="List Paragraph")
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.4)
        lead, rest = (it if isinstance(it, tuple) else (None, it))
        r = p.add_run("•  ")
        r.font.color.rgb = ORANGE
        r.font.size = Pt(size)
        if lead:
            r = p.add_run(lead)
            r.bold = True
            r.font.size = Pt(size)
        r = p.add_run(rest)
        r.font.size = Pt(size)


def shade(cell, hexcol):
    tcPr = cell._element.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol)
    tcPr.append(s)


def borders(table):
    tblPr = table._element.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "C9CFD8")
        b.append(e)
    tblPr.append(b)


def table(header, rows, widths=None, size=9):
    t = d.add_table(rows=1, cols=len(header))
    borders(t)
    for i, txt in enumerate(header):
        c = t.rows[0].cells[i]
        shade(c, "0F2747")
        c.paragraphs[0].text = ""
        r = c.paragraphs[0].add_run(txt)
        r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor(0xF7, 0xF5, 0xF2)
    for k, row in enumerate(rows):
        cells = t.add_row().cells
        for i, txt in enumerate(row):
            p = cells[i].paragraphs[0]
            bold = isinstance(txt, tuple)
            r = p.add_run(txt[0] if bold else str(txt))
            r.font.size = Pt(size); r.bold = bold
            if k % 2:
                shade(cells[i], "F3F1EE")
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    if not any(header):
        t._element.remove(t.rows[0]._tr)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------- content ----------
t = d.add_paragraph()
r = t.add_run("Campaign brief: Toyota C-HR Hybrid pre-booking")
r.bold = True; r.font.size = Pt(20); r.font.color.rgb = NAVY
t.paragraph_format.space_after = Pt(2)
para("Meta (Facebook + Instagram) · Prepared for our ads specialist · 16 December 2026", size=10, color=ORANGE, space_after=10)

h("1. The job in one line")
para("Get people in Perth to put a deposit on one of three 2019 Toyota C-HR Hybrids before the cars land in January 2027, "
     "while they can still lock in the lower pre-booking price.", size=10.5)

h("2. Business")
table(["", ""], [
    [("Business",), "Monsoor Motors Pty Ltd (ABN 31 695 324 193), licensed car dealer, MV Dealer Licence MD32748"],
    [("Yard",), "530 Albany Highway, Victoria Park WA 6100"],
    [("Phone / text / WhatsApp",), "0434 137 393"],
    [("Email / web",), "info@monsoormotors.com.au · monsoormotors.com.au"],
    [("Our contact for this campaign",), "Md Arfan Uz Zaman, CEO – AI, Digital Marketing & Business Development"],
    [("Approval",), "Mohammod A Monsor (Director) approves every launch, budget change and pause"],
], widths=[5, 12])

h("3. The offer")
para("Three 2019 Toyota C-HR Hybrids (1.8 hybrid), bought at auction in Japan, arriving in Perth in January 2027.", size=10)
table(["Car", "Colour", "Km", "Pre-booking price", "Key features"], [
    [("The G (Pearl)",), "Pearl white", "44,000", ("$28,990 + stamp duty",), "Modellista Aero kit, 9-inch navigation, reversing camera, blind-spot monitor, LED headlights, radar cruise, seat heaters, half-leather"],
    [("Mode-Bruno",), "Pearl white, brown roof", "106,000", ("$26,990 + stamp duty",), "Modellista Aero kit, brown mica roof, 18-inch alloys, round fog lights, radar cruise, half-leather, push start"],
    [("Mode-Nero",), "Black", "101,000", ("$25,990 + stamp duty",), "Mode-Nero kit, LED headlights, radar cruise, seat heaters, half-leather, push start, alloy wheels"],
], widths=[2.6, 2.6, 1.6, 3.2, 7.0])
bullets([
    ("How it works: ", "choose a car → pay a deposit, which locks the pre-booking price → collect in January at the Victoria Park yard."),
    ("Why now: ", "the price goes up when the cars arrive. Only three cars."),
    ("Finance: ", "available, subject to lender approval. Never show repayment figures in an ad."),
    ("Deposit amount and refund terms: ", "being confirmed by the owner in writing. Do not state an amount until we send it."),
])

h("4. Objective, dates and budget")
table(["", ""], [
    [("Objective",), "Leads (Instant form, 'Higher intent' type). Messages to Messenger / Instagram / WhatsApp are welcome too"],
    [("Start",), "Thu 17 Dec 2026, on the owner's yes. Build paused first for review"],
    [("End",), "When all three cars have deposits, or 31 Jan 2027 at the latest"],
    [("C-HR budget",), "$320 lifetime: $260 prospecting (17 Dec – 31 Jan) + $60 retargeting (1 – 31 Jan). If Meta's minimum blocks the $60 ad set, move it to prospecting"],
    [("Total Meta budget",), "$500 for everything, shared with our December Special campaign ($180). The total may not go over $500"],
    [("Schedule",), "Lifetime budgets, ads 7:00 – 21:00 Perth time (we reply to leads in those hours)"],
    [("Placements",), "Advantage+ placements, Audience Network off"],
    [("Special ad category",), "None (we sell cars, not credit). If Meta forces 'Financial products', switch locations to a radius round the yard"],
], widths=[4, 13])
para("Realistic expectation at this budget (our estimate, not a promise): 5–10 form leads at about A$30–60 each, and 1–2 deposits. "
     "Judge on real conversations and deposits, not Meta's learning phase. Don't judge an ad set before it has spent about $25.", size=9.5)

h("5. Audience and locations")
h("Who buys", 2)
bullets([
    "Professionals and young couples (25–45) in the inner suburbs wanting a stylish, economical hybrid.",
    "Families and commuters in the south-east corridor, where Toyota hybrids are popular for commuting and rideshare (Uber, DiDi). Large South Asian communities.",
    ("Age: ", "21+. Gender: all."),
    ("Interest suggestions (Advantage+ audience): ", "Toyota, hybrid vehicle, Toyota Prius, fuel economy, Japanese imports, Uber, DiDi."),
])
h("Locations: paste into Meta (Add locations in bulk → Postcodes → Australia)", 2)
p = para("6100, 6101, 6151, 6152, 6004, 6000, 6005, 6006, 6007, 6050, 6153, 6103, 6051, 6107, 6155, 6148, 6147, 6110, 6112, 6164, 6149, 6150", size=10.5)
p.runs[0].bold = True
para("Use 'People living in this location', not 'living in or recently in', so we don't pay for people passing through the CBD or airport. "
     "Chosen from ABS Census 2021 data (income, age 20–34, languages) for the 54 postcodes within 25 km of the yard.", size=9.5)
table(["Group", "Postcodes and suburbs", "Distance"], [
    [("Inner suburbs",), "6100 Victoria Park, Burswood, Lathlain · 6101 East Victoria Park, Carlisle · 6103 Rivervale · 6004 East Perth · 6151 South Perth, Kensington · 6051 Maylands · 6000 Perth CBD · 6152 Como, Manning, Karawara, Waterford, Salter Point · 6050 Mount Lawley · 6005 West Perth · 6006 North Perth · 6007 Leederville · 6153 Applecross, Mount Pleasant, Ardross", "0.8–7.7 km"],
    [("South-east corridor",), "6148 Riverton, Rossmoyne, Shelley, Ferndale · 6107 Cannington, Beckenham, Kenwick, Queens Park, Wilson, Wattle Grove · 6147 Langford, Lynwood, Parkwood · 6149 Bull Creek, Leeming · 6150 Murdoch, Bateman, Winthrop · 6155 Canning Vale, Willetton · 6110 Gosnells, Huntingdale, Southern River · 6164 Success, Atwell, Jandakot, Aubin Grove · 6112 Armadale, Harrisdale, Piara Waters, Forrestdale", "6.7–23.6 km"],
], widths=[3.2, 11.8, 2])

h("6. Campaign structure")
table(["Ad set", "Who", "Where", "Budget"], [
    [("A. Prospecting",), "New people, 21+, interest suggestions above", "The 22 postcodes, living in", "$260, 17 Dec – 31 Jan"],
    [("B. Retargeting",), "Page and Instagram engagers (90 days), 50%+ viewers of our C-HR videos, people who messaged the Page, people who opened the form but didn't send it", "Perth, 40 km radius", "$60, 1 – 31 Jan"],
], widths=[3, 7.5, 3.5, 3])
para("Exclude people who already sent the C-HR form from both ad sets. On hold (not in budget): a 7-day language test for Bengali, Nepali, Punjabi, Hindi and Urdu speakers within 25 km.", size=9.5)

h("7. Instant form (Higher intent)")
bullets([
    "Which C-HR do you want? Mode-Nero / Mode-Bruno / The G (pearl) / Not sure yet",
    "When could you pay the deposit? This week / Before the cars arrive / Just looking for now",
    "Will you need finance? Yes / No / Not sure",
    "Do you have a car to trade in? Yes / No",
    "Contact: full name, phone number, postcode",
    "Privacy policy link: the owner will confirm the website URL",
    "End screen: \"Thanks. We'll call you on the number you gave. Questions now? Call or text 0434 137 393.\"",
])

h("8. Ad copy (draft, edit freely, keep the facts)")
para("Headline: ", bold_lead=None, size=10).add_run("Toyota C-HR Hybrid: booking for January").bold = True
para("Button: Book now (form) or Send message", size=10)
q = para("Three 2019 Toyota C-HR Hybrids land in Perth in January. Book yours now at the pre-booking price:\n"
         "The G (pearl), 44,000 km: $28,990\nMode-Bruno, 106,000 km: $26,990\nMode-Nero, 101,000 km: $25,990\n"
         "All + stamp duty. A deposit holds your car. The price goes up when they arrive. Finance available*.\n"
         "Monsoor Motors · 530 Albany Highway, Victoria Park · MV Dealer Licence MD32748\n*Subject to lender approval.", size=10)
q.paragraph_format.left_indent = Cm(0.6)

h("9. Creative supplied")
para("All files are in brand colours (navy #0F2747, orange #FF5F15, Montserrat). We'll send them in a shared folder.", size=10)
table(["File", "Format", "Use", "Status"], [
    [("Carousel v4 'Booking for January'",), "8 slides, 1080×1350 (4:5)", "Main feed ad: cover, one slide per car with features, auction photos, comparison, how booking works, CTA", "Ready, final check by owner"],
    [("Static ad 'Price' (v2-B)",), "1080×1350", "Feed single image", "Chosen by owner"],
    [("Static ad 'January' (v2-A)",), "1080×1350", "A/B test against v2-B", "Ready"],
    [("Video 'The Ship'",), "24 s, 1080×1920 (9:16)", "Reels and Stories", "Awaiting owner OK"],
    [("3D concept reel 'Price locked'",), "15 s, 9:16", "Reels and Stories (hook test)", "Awaiting owner OK"],
], widths=[4.4, 3.4, 6.2, 3])
para("Wanted from you if you can: a 1:1 version of the best performer, and in January a 'Now in Perth' update with real yard photos once the cars arrive.", size=9.5)

h("10. Rules we must keep (Australian Consumer Law and Meta policy)")
bullets([
    ("Price: ", "always \"$X + stamp duty\". Never \"drive away\". Prices must match the website and the cars."),
    ("Truthful: ", "never change a car's colour, condition, km or features. Only say \"2 left\" / \"1 left\" when it's true, the same day."),
    ("Sold car: ", "take it out of every ad the same day (advertising a sold car can be bait advertising)."),
    ("AI disclosure: ", "the carousel cover, static ads and videos contain digitally created scenes. Tick Meta's AI disclosure on upload. The auction-photo slide shows the real cars."),
    ("Plates: ", "must stay blank or blurred."),
    ("Finance: ", "no repayment figures, no approval promises. Keep \"*Finance subject to lender approval\"."),
    ("Licence: ", "show MV Dealer Licence MD32748 in the copy or creative."),
    ("Approval: ", "nothing goes live, no budget change and no pause without the owner's yes. Total spend never over $500."),
])

h("11. Leads, reporting and handover")
bullets([
    ("Lead handling: ", "we call every form lead the same day and reply to messages within 5 minutes, 7:00–21:00."),
    ("Report: ", "every Monday and Thursday: spend, reach, frequency, leads, cost per lead, leads by car and postcode, best and worst ad, and what you'd change."),
    ("Account: ", "our ad account, Page and Instagram details will be shared through Meta Business access (no passwords). A Monsoor Motors business portfolio is being set up."),
    ("Tracking: ", "no Meta Pixel yet. Website tracking is planned with our website provider; this campaign uses the Instant form."),
])

para("")
para("Questions: Md Arfan Uz Zaman · 0434 137 393 · info@monsoormotors.com.au", size=10, color=NAVY)

d.save(OUT)
print("saved", OUT)
