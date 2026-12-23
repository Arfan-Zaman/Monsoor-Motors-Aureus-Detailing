"""Build Aureus Detailing SEO FAQs: a review doc + copy-paste HTML/JSON-LD for the developer.
Visible text and schema come from the same data, so they always match (a Google rule).
Run: /opt/miniconda3/bin/python -I Tools/aureus_faq_build.py
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_MD = ROOT / "SEO" / "Aureus-FAQs-SEO-2026-12-23.md"
OUT_HTML = ROOT / "SEO" / "aureus-faq-snippets.html"

PAGES = {
 "home": {
  "url": "https://www.aureusdetailing.com.au/",
  "heading": "Car detailing in Perth: common questions",
  "faqs": [
   ("How much does car detailing cost in Perth with Aureus Detailing?",
    "Our packages start at $149 for a sedan or hatch (Level 1 Express), $199 for Level 2 Premium and $299 for Level 3 Ultimate Showroom Finish. SUVs, 4WDs and utes are $20 extra, and vans and commercial vehicles $40 extra. All prices are in AUD and include GST."),
   ("Do you come to me, or do I bring the car to you?",
    "Both. Our mobile service comes to your home or workplace anywhere within 20 km of Victoria Park at the same price. Or drop your car off at our workshop at 530 Albany Highway, Victoria Park WA 6100."),
   ("Which Perth suburbs do you cover with no travel fee?",
    "Anywhere within 20 km of our Victoria Park workshop, including Perth CBD, South Perth, Como, Kensington, Burswood, Belmont, Subiaco, Nedlands and Canning Vale. Further out? Call 0434 137 393 and we'll tell you whether we can come."),
   ("Do you need my water or power for a mobile detail?",
    "No. Our mobile unit carries its own filtered water and power, so we can detail your car in a driveway, an apartment visitor bay or an office car park. We just need a safe, level spot to park next to your car."),
   ("How long does a car detail take?",
    "About 1 hour 30 minutes for Level 1 Express, 2 hours 30 minutes for Level 2 Premium and 4 hours for Level 3 Ultimate. Paint correction and ceramic coating take longer, and we'll give you a time when you book."),
   ("When and how do I pay?",
    "You pay when the job is finished, by card, EFTPOS or cash. There's no deposit, and you can check the car before you pay. Prices include GST."),
   ("Can I reschedule my booking?",
    "Yes. Rescheduling is free up to 4 hours before your appointment. Book online or call 0434 137 393 to move it."),
   ("What happens if it rains on my mobile booking day?",
    "If you have undercover parking, such as a garage or carport, we go ahead as booked. If not, you can drop the car at our undercover Victoria Park workshop instead, or move the booking to the next clear day at no charge."),
   ("Can you detail my car before I sell it?",
    "Yes. A pre-sale detail helps a car photograph well and look cared for at inspections. Level 2 Premium suits most cars, and Level 3 Ultimate adds clay bar, ceramic sealant and headlight restoration for cars that need more."),
   ("Do you detail SUVs, utes, vans and fleet vehicles?",
    "Yes. SUVs, 4WDs and utes are $20 extra on any package, and vans and commercial vehicles $40 extra. For a fleet or several vehicles at once, ask for a quote and we'll price the job for you."),
  ]},
 "packages": {
  "url": "https://www.aureusdetailing.com.au/packages",
  "heading": "Choosing a detailing package",
  "faqs": [
   ("What is the difference between Level 1, Level 2 and Level 3?",
    "Level 1 Express ($149) is a snow-foam hand wash, wheels, tyres, windows and an interior vacuum. Level 2 Premium ($199) adds polish, wax sealant, an interior steam clean and leather care. Level 3 Ultimate ($299) adds clay bar, a 6-month ceramic sealant, seat shampoo and headlight restoration."),
   ("Which detailing package should I choose?",
    "Choose Level 1 for a regular clean, Level 2 for a full interior and exterior refresh, and Level 3 if the paint feels rough, the seats are stained or you're selling the car. Not sure? Call 0434 137 393 and we'll suggest one."),
   ("Can I add extras to a package?",
    "Yes. Add headlight restoration ($60), an engine bay clean ($60), one-step paint correction ($120) or two-step paint correction ($200) when you book. Ceramic coating starts from $699."),
   ("Are your prices the same for mobile and workshop detailing?",
    "Yes. The package price is the same whether we come to you within 20 km of Victoria Park or you drop the car at our workshop. All prices include GST."),
  ]},
 "services": {
  "url": "https://www.aureusdetailing.com.au/services",
  "heading": "Paint protection and correction questions",
  "faqs": [
   ("How much does ceramic coating cost in Perth?",
    "Ceramic coating at Aureus Detailing starts from $699. The final price depends on the size and condition of the car, and on whether the paint needs correction first. Ask for a quote and we'll price your car."),
   ("Is ceramic coating better than wax?",
    "For protection, yes. Wax sits on top of the paint and wears off quickly in Perth's sun and heat. A ceramic coating bonds to the clear coat and lasts much longer, gives stronger UV protection, and makes the car easier to wash."),
   ("What is the difference between one-step and two-step paint correction?",
    "One-step correction ($120) is a single machine polish that removes much of the light swirling, haze and oxidation. Two-step correction ($200) adds a cutting stage first, removing more of the deeper scratches and swirls before a finishing polish."),
   ("Can you fix cloudy or yellow headlights?",
    "Yes. Headlight restoration is $60. We wet-sand the lenses in stages, polish them clear and add a UV sealant to slow them going yellow again."),
  ]},
}

def schema(page):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in page["faqs"]]}

def html_block(key, page):
    items = "\n".join(
        f'    <details class="faq-item">\n      <summary><h3>{html.escape(q)}</h3></summary>\n      <p>{html.escape(a)}</p>\n    </details>'
        for q, a in page["faqs"])
    js = json.dumps(schema(page), ensure_ascii=False, indent=2)
    return (f'<!-- ===== {key.upper()} PAGE ({page["url"]}) : replace the existing FAQ section and FAQPage script ===== -->\n'
            f'<section id="faq" aria-labelledby="faq-{key}">\n  <h2 id="faq-{key}">{html.escape(page["heading"])}</h2>\n{items}\n</section>\n'
            f'<script type="application/ld+json">\n{js}\n</script>\n')

def words(s): return len(s.split())

blocks = [html_block(k, p) for k, p in PAGES.items()]
OUT_HTML.write_text("<!-- Aureus Detailing FAQ snippets, generated by Tools/aureus_faq_build.py (23 Dec 2026).\n"
                    "Visible text and schema are identical. One FAQPage per page. Do not copy the same questions onto other pages. -->\n\n"
                    + "\n\n".join(blocks), encoding="utf-8")

md = [open(ROOT / "SEO" / "_faq_header.md", encoding="utf-8").read()]
for key, page in PAGES.items():
    md.append(f"\n## {key.capitalize()} page: {page['url']}\nSection heading (H2): **{page['heading']}**\n")
    for i, (q, a) in enumerate(page["faqs"], 1):
        md.append(f"**{i}. {q}**  \n{a} *({words(a)} words)*\n")
md.append("\n---\nCopy-paste HTML + JSON-LD for the developer: `SEO/aureus-faq-snippets.html` (built from the same text, so the schema matches the page exactly).\n")
OUT_MD.write_text("\n".join(md), encoding="utf-8")
for k, p in PAGES.items():
    print(k, len(p["faqs"]), "Qs; longest answer", max(words(a) for _, a in p["faqs"]), "words")
