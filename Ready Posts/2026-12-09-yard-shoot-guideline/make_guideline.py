"""Builds the yard shoot guideline letter on the Monsoor letterhead.
Run from the repo root: /opt/miniconda3/bin/python -I "Ready Posts/2026-12-09-yard-shoot-guideline/make_guideline.py"
Then: Tools/docx_to_pdf.sh on the .docx."""
import copy, os, docx
from docx.shared import Pt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Monsoor-Yard-Shoot-Guideline.docx")
d = docx.Document("Brand Kit/05 Documents/Monsoor-Letterhead.docx")
body = d.element.body
for p in list(d.paragraphs):
    body.remove(p._element)
sect = body[-1]  # sectPr stays last

def add(text="", style="Normal", bold_lead=None, after=6):
    p = d.add_paragraph(style=style)
    if bold_lead:
        p.add_run(bold_lead).bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(after)
    return p

def h(text, new_page=False):
    p = add("", after=3)
    p.paragraph_format.page_break_before = new_page
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.keep_with_next = True

def bullets(items):
    for it in items:
        lead, _, rest = it.partition("||")
        p = add(rest if rest else lead, "Normal", bold_lead=("•  " + lead + " ") if rest else "•  ", after=2)
        p.paragraph_format.left_indent = Pt(14)
        p.paragraph_format.first_line_indent = Pt(-14)

add("10 December 2026")
add("To: The Monsoor Motors yard team", after=2)
add("530 Albany Highway, Victoria Park WA 6100")
add("Subject: Filming guideline for three yard videos", bold_lead="", after=6).runs[0].bold = True
add("Dear team,")
add("We want more Perth people to follow our Facebook and Instagram pages and talk to us there. "
    "Over the last 30 days our videos were viewed about 47,600 times, but only 41 people followed the page. "
    "The videos that did best all had one of you on camera. Plain \"for sale\" videos with a list of features did worst.")
add("So we are asking you to film three short videos in the yard. You film, we edit. "
    "Each one takes about 15 minutes. Please follow the steps below.")

h("Video 1: One question, the whole yard (20 to 30 seconds)")
bullets([
    "The idea:||one person walks the yard and asks three staff the same question: \"Which car here would you buy with your own money?\"",
    "Film:||each person standing next to the car they pick. They name the car and give one honest reason. 5 to 7 seconds each.",
    "Also film:||the walk between people, and one wide shot of each car picked.",
    "Keep it real:||no script. If someone laughs or stumbles, keep it. Only pick cars that are in stock today.",
])

h("Video 2: Check it like a dealer (30 to 45 seconds)")
bullets([
    "The idea:||one staff member shows three checks every WA buyer should do, using one real car from our stock.",
    "Check 1:||the PPSR search. Close shot of the VIN plate. Say: \"A PPSR check costs $2 and shows money owing, write-offs and stolen cars.\"",
    "Check 2:||the logbook. Close shot of the service pages. Say: \"Look for a service every 10,000 to 15,000 km or every six months.\"",
    "Check 3:||the dealer warranty. Say: \"Buy from a licensed dealer and eligible cars come with a statutory warranty. Ask us what applies to this car.\"",
    "Before filming:||ask Monsor which car to use, and check the warranty line with him.",
])

h("Video 3: Just landed (12 to 15 seconds)")
bullets([
    "The idea:||show a new arrival as a reveal, not a walkaround.",
    "Film:||one steady shot of the reveal (the cover coming off, or the car rolling in). Then two close shots: the dash with the odometer, and a wheel.",
    "Finish:||one slow pass along the side of the car, ending where the first shot started.",
    "Tell us:||the year, model, kilometres and price exactly as on the listing. We add them as text.",
])

h("How to film on a phone")
bullets([
    "Hold the phone upright (vertical). Wipe the lens first.",
    "Use the back camera at 4K or 1080p. No filters, no zoom, no beauty mode.",
    "Film in daylight with the sun behind you, not behind the person or the car.",
    "Stand about one arm's length from the person. Keep the face in the middle of the frame, not at the top or bottom.",
    "Hold each shot steady for two seconds before and after the action. We cut on movement.",
    "Film each shot twice. Keep the natural yard sound. No music.",
])

h("Rules we must follow", new_page=True)
bullets([
    "Real stock cars only. Do not hide damage and do not change anything about the car.",
    "Number plates: we blur them in the edit. You do not need to cover them.",
    "Only film staff who have agreed to be on camera. Do not film customers unless they have agreed in writing.",
    "Say only what is true. No promises on price, finance approval or warranty beyond what the listing says.",
    "Keep other dealers' signs and other people's cars out of frame where you can.",
])

h("Sending the footage")
bullets([
    "Send the original video files, not screen recordings or forwarded copies. In WhatsApp, send them as a document so the quality stays.",
    "Add one line per video: which video it is (1, 2 or 3), the car, and who is on camera.",
    "Please send the first video within one week of this letter.",
])

add("")
add("Thank you. Your faces are what people in Perth respond to, so this will make a real difference.")
add("Kind regards,", after=18)
add("Md Arfan Uz Zaman", after=0).runs[0].bold = True
add("CEO – AI, Digital Marketing & Business Development, Monsoor Motors", after=0)
add("0434 137 393 · info@monsoormotors.com.au")

body.remove(sect); body.append(sect)
for s_ in d.sections:  # the template footer still has the [ABN] placeholder
    for p in s_.footer.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[ABN]", "31 695 324 193")
d.save(OUT)
print("Saved", OUT)
