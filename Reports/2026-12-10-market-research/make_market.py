"""Perth market research: where to focus, how to sell more cars, on the Monsoor letterhead.
Run from repo root: /opt/miniconda3/bin/python -I "Reports/2026-12-10-28-day-progress-report/make_plan.py"; then Tools/docx_to_pdf.sh."""
import os, docx
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__)); CH = os.path.join(HERE, "charts")
OUT = os.path.join(HERE, "Monsoor-Perth-Market-Research.docx")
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
p = add("Perth Market Research: Where to Focus and How to Sell More Cars", after=2, size=18, bold=True); p.runs[0].font.color.rgb = NAVY
add("Which cars Perth wants, how buyers shop, where we stand, and what to do next", after=8)

h("In short")
bullets([
    "Perth wants Toyotas, utes and SUVs.||HiLux and Prado are the most searched cars in Perth (1,300 searches a month each), then RAV4 and Corolla. Across Australia, the top used sellers in 2025 were Ranger, HiLux, Corolla, i30 and CX-5, and 4WDs and SUVs make up about half of used sales.",
    "Hybrids are our best opening.||Used hybrids keep 93.4% of their value, the best of any fuel type, and Perth petrol reached about 245 cents a litre in October. Our C-HR hybrid reels were among our best posts.",
    "Three kinds of lead are worth the most:||people who want to sell their car (\"sell my car perth\", A$10.69 an ad click), people who need finance (A$14 to A$23 a click), and people looking for a specific model (under A$1 a click).",
    "Our website cannot be found on Google yet.||It ranks for 10 keywords and gets almost no visits. A large Perth dealer, Westside Auto, ranks for 17,204 keywords with about 148,000 visits a month, mostly from a page for each make and model.",
    "Trust decides the sale.||Only 36% of buyers fully trust what dealers tell them. Video, clear drive-away prices, history checks and warranty are how a small dealer wins against Facebook private sellers.",
])

h("1. Which cars Perth wants")
pic("model_demand.png", after=2)
bullets([
    "Most searched in Perth:||Toyota HiLux and Prado (1,300 a month each), RAV4 (880), Corolla (720), then Camry, LandCruiser, Mercedes-Benz, BMW and Hyundai i30 (480 each).",
    "Best sellers in Australia, 2025:||Ford Ranger, Toyota HiLux, Toyota Corolla, Hyundai i30 and Mazda CX-5. About 2.32 million used cars were sold, the same as 2024, and dealers now handle almost half of all sales.",
    "Body types:||4WDs were almost half of used sales in September 2026, and SUVs are the largest group. Only 6.6% of used cars sold were manuals.",
    "Our stock today||(Mercedes-Benz, Lexus, Kluger, Outlander, HiAce, C-HR, MG ZS, Mazda 3, Elantra, Golf) covers the middle of the list. We have no HiLux, Prado, RAV4 or Corolla, which are the four most searched cars.",
    "Budget:||about 60% of buyers plan to spend under $30,000.",
])

h("2. Hybrids and Japanese imports")
bullets([
    "Value:||used hybrids up to five years old kept 93.4% of their value in May 2026, the best of any fuel type, and were discounted the least.",
    "Share:||hybrids were 1 in 10 used cars up to five years old sold in May 2026. EVs, hybrids and plug-ins together were 8.9% of all used sales in December 2025.",
    "Fuel prices in Perth||rose from about 189 cents a litre in March to about 245 cents in October 2026 (weekly peaks, FuelWatch). Higher fuel prices push buyers towards hybrids.",
    "Search demand in Perth:||Japanese import cars 720 a month, Corolla Hybrid 170, C-HR 140, hybrid cars 140. Demand is smaller than for the big models, and few dealers target it, so it is cheap to reach.",
    "Gap:||we found no WA figures for Japanese import hybrids. Our own enquiries will be the best measure once leads are tracked.",
])

h("3. How Perth buyers shop")
pic("intent_demand.png", after=2)
bullets([
    "Trust is low:||only 36% of buyers fully trust information from dealers. Clear prices, trade-in values and vehicle history build confidence.",
    "Video sells:||listings with video get up to 54% more views (Carsales).",
    "Buyers are coming back to dealers:||almost 40% now prefer to buy from a dealer, up from about 20% in 2023. Quality and reliability come first for almost 70% of used buyers.",
    "Finance:||26% of Australians financed their latest car. Finance searches in Perth cost A$14 to A$23 an ad click, so other dealers value these buyers highly.",
    "Where they look:||in Victoria, used cars sold online were split between Facebook (39%), Carsales (38%) and Gumtree (18%). This is Victorian data from 2024, but Perth is likely to be similar.",
])

h("4. The market right now")
bullets([
    "Prices are soft:||national used car sales fell 6.6% in the first half of 2026, in every state including WA, and buyers had more room to bargain. Petrol and diesel car values fell about 5% in a year, while EV and hybrid values held.",
    "Cars take longer to sell:||about 47 to 53 days on average nationally.",
    "Perth is growing:||WA is the fastest-growing state, and Perth grew 2.4% in 2024–25, mainly from overseas migration (37,300 people). WA mining jobs hit a record 141,531. New arrivals need affordable cars and often need finance.",
    "Timing:||December is the slowest month (sales fell 11% from November in 2025). January rebounds, and June (end of financial year) is the busiest month of the year.",
])

h("5. Where we stand against other dealers")
pic("web_gap.png", after=2)
bullets([
    "Albany Highway||is a dealer strip, with John Hughes Used in Victoria Park and easyauto123 in Cannington close by. Big dealers win on stock range and Google. We win on being family-run, personal and fast.",
    "Website:||the new Monsoor website (16 December) needs a page for each make and model we sell, plus pages for \"we buy cars\", finance and Japanese imports. This is how Westside Auto gets most of its Google traffic.",
    "Facebook:||our best posts were people-led and car-led: the Mercedes-Benz reel (5,795 views), the C-HR hybrid (2,761), finance (1,888) and \"thinking of selling your car?\" (1,322).",
])

h("6. Where to focus to sell more cars")
bullets([
    "Stock what Perth searches for.||Add Toyota HiLux, RAV4 and Corolla (including Corolla Hybrid) under $30,000, and keep a few SUVs such as Kluger, CX-5 and Sportage. Buy carefully, because prices are soft and cars take about 50 days to sell.",
    "Make hybrids and Japanese imports our speciality.||Keep C-HR, Corolla Hybrid and Prius in stock, show the Japanese auction sheet before we bid, and make fuel savings the message while petrol stays high.",
    "Run \"we buy cars\" as its own lead stream.||These leads cost other dealers about A$10 a click on Google, so people who want to sell are valuable. Buying from the public also gets us stock at the right price.",
    "Put finance up front.||Show weekly repayments on every post and listing, and run a finance pre-approval form. New arrivals and tradies often need finance.",
    "Build trust in every listing.||A walkaround video, the drive-away price, the PPSR check and the warranty on every car. Staff on camera, not only the car.",
    "Build the website for Google.||A page for each make and model, plus pages for we buy cars, finance and Japanese imports. Add one blog or buyer guide a week.",
    "Plan around the calendar.||Ads start on 15 December to build the audience in a quiet month, push hard in January, and plan the biggest push for June (end of financial year).",
])
h("What we will measure")
bullets([
    "Leads each week by type:||buyers, sellers (we buy cars) and finance.",
    "Which models get the most enquiries,||and how many days each car takes to sell.",
    "Cost per lead||from Facebook and Google ads, from 15 December.",
])

add("Kind regards,", after=8).paragraph_format.space_before = Pt(8)
add("Md Arfan Uz Zaman", after=0, bold=True)
add("CEO – AI, Digital Marketing & Business Development, Monsoor Motors", after=4)
add("Sources: Ubersuggest (Perth Google search volumes and click costs, and website data, read 10 December 2026; these are estimates). "
    "AADA and AutoGrab used vehicle reports via CommBank, WhichCar and AutoGrab (2025–2026); AFMA/GoAuto (H1 2026); Pickles quarterly reports; "
    "Carsales buyer research; Money.com.au; Consumer Affairs Victoria (2025); ABS and the Centre for Population; WA FuelWatch; WA Department of Mines. "
    "Figures are national unless marked as Perth or WA. Facebook numbers are from Meta Business Suite.", size=8)

body.remove(sect); body.append(sect)
for s_ in d.sections:
    for p in s_.footer.paragraphs:
        for r in p.runs: r.text = r.text.replace("[ABN]", "31 695 324 193")
d.save(OUT); print("Saved", OUT)
