"""Car Smarts E03: Japanese auction grades explained (carousel, 6 cards, 1080x1350).
Facts checked 11 Dec 2026 against AAA Japan, TopRank Europe and Kobe Motor. Grading differs between auction houses."""
META = dict(code="E03", title="Japanese auction grades explained")


def rows(items):
    h = 520 // len(items)
    out = ""
    for i, (g, name, text) in enumerate(items):
        line = "" if i == 0 else "border-top:3px solid #0F27471f;"
        out += (f'<div style="position:absolute;left:0;right:0;top:{i * h}px;height:{h}px;display:flex;align-items:center;gap:36px;padding:0 50px;{line}">'
                f'<div style="width:190px;height:{min(h - 44, 150)}px;border-radius:26px;background:#0F2747;color:#F7F5F2;display:flex;align-items:center;'
                f'justify-content:center;font-weight:900;font-size:{84 if len(g) < 3 else 70}px;flex:none">{g}</div>'
                f'<div><div style="font-weight:900;font-size:46px;color:#FF5F15">{name}</div>'
                f'<div style="font-weight:600;font-size:36px;line-height:1.2;margin-top:6px">{text}</div></div></div>')
    return f"<div class=paper>{out}</div>"


CARDS = [
    dict(name="cover", kicker="Japanese imports", head="What the <b>grade</b> on a Japanese car really means",
         art='<div class=paper><div style="position:absolute;left:50px;top:44px;font-weight:800;font-size:34px;letter-spacing:5px" class=grey>AUCTION SHEET</div>'
             '<div style="position:absolute;left:50px;top:120px;width:400px;height:340px;border:8px solid #0F2747;border-radius:28px">'
             '<div style="font-weight:800;font-size:32px;letter-spacing:4px;padding:26px 30px 0" class=grey>GRADE</div>'
             '<div class=big style="font-size:210px;padding-left:26px">4.5</div></div>'
             '<div style="position:absolute;left:490px;top:120px;width:400px;height:340px;border:8px solid #0F2747;border-radius:28px">'
             '<div style="font-weight:800;font-size:32px;letter-spacing:4px;padding:26px 30px 0" class=grey>INTERIOR</div>'
             '<div class=big style="font-size:210px;padding-left:34px">B</div></div>'
             '<svg style="position:absolute;left:20px;top:92px" width="470" height="400" viewBox="0 0 470 400"><ellipse cx="235" cy="200" rx="222" ry="186" fill="none" stroke="#FF5F15" stroke-width="12"/></svg></div>',
         foot="Swipe for every grade →"),
    dict(name="s_6_5", kicker="Top grades", head="<b>S, 6 and 5:</b> close to new",
         art=rows([("S", "As new", "About a year old, very low kilometres"), ("6", "Almost new", "Up to about three years old"),
                   ("5", "Excellent", "Only very small marks")])),
    dict(name="4_5_and_4", kicker="Most common", head="<b>4.5 and 4:</b> clean used cars",
         art=rows([("4.5", "Very good", "Slight marks only"), ("4", "Good used car", "A few visible marks, some interior wear")])),
    dict(name="3_5_and_3", kicker="Look closer", head="<b>3.5 and 3:</b> expect some work",
         art=rows([("3.5", "Noticeable marks", "Scratches or dents, some bodywork needed"), ("3", "Many marks", "Large scratches, dents or rust")])),
    dict(name="r_and_ra", kicker="Repair history", head="<b>R and RA:</b> the car has been repaired",
         art=rows([("R", "Accident repair", "Ask exactly what was fixed"), ("RA", "Lighter repair", "Minor or already fixed. Not every auction uses RA")])),
    dict(name="read_the_sheet", kicker="Remember", head="The grade is the <b>headline.</b> Read the whole sheet.",
         art='<div class=paper><div class=row style="top:36px"><div class=num style="width:96px;height:96px;font-size:56px">1</div>Grading differs between auction houses</div>'
             '<div class=row style="top:186px"><div class=num style="width:96px;height:96px;font-size:56px">2</div>Check the car map and the notes too</div>'
             '<div class=row style="top:336px;font-size:46px"><div class=num style="width:96px;height:96px;font-size:56px">3</div>On pre-orders, we show you the sheet before we bid</div></div>',
         foot="Call 0434 137 393 · monsoormotors.com.au"),
]
