"""Small drawing helpers shared by the Car Smarts episodes (plain HTML strings)."""


def tick(w):
    return (f'<div class=box><svg viewBox="0 0 60 60"><path class="fx-draw" data-w="{w}" pathLength="1" d="M10 32 L25 46 L50 14" '
            'fill="none" stroke="#FF5F15" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def cross(w):
    return (f'<div class=box style="border-color:#0F274766"><svg viewBox="0 0 60 60"><path class="fx-draw" data-w="{w}" pathLength="1" '
            'd="M14 14 L46 46 M46 14 L14 46" fill="none" stroke="#0F2747" stroke-width="8" stroke-linecap="round"/></svg></div>')


def row(top, label, w, mark=tick, size=52):
    return f'<div class=row data-w="{w}" style="top:{top}px;font-size:{size}px">{mark(w)}{label}</div>'


CAR = ('<svg viewBox="0 0 520 220" width="{w}" style="position:absolute;left:{x}px;top:{y}px"><path d="M30 150 L60 95 Q70 78 92 74 L170 60 Q215 22 290 22 L350 22 '
       'Q400 24 440 74 L478 84 Q500 90 500 112 L500 150 Z" fill="#0F2747"/><path d="M190 66 Q225 38 288 38 L300 38 L300 78 L176 78 Z M316 38 L348 38 Q384 40 414 78 L316 78 Z" '
       'fill="#F7F5F2"/><circle cx="140" cy="158" r="42" fill="#0F2747" stroke="#F7F5F2" stroke-width="10"/><circle cx="140" cy="158" r="14" fill="#F7F5F2"/>'
       '<circle cx="400" cy="158" r="42" fill="#0F2747" stroke="#F7F5F2" stroke-width="10"/><circle cx="400" cy="158" r="14" fill="#F7F5F2"/></svg>')

SIGN = ('<svg viewBox="0 0 400 120" width="{w}" style="position:absolute;left:{x}px;top:{y}px"><path class="fx-draw" data-w="{cue}" pathLength="1" '
        'd="M10 80 C40 10 60 10 70 70 C80 110 100 20 120 60 C135 90 150 30 170 62 C190 95 215 40 240 66 C270 95 320 60 390 50" fill="none" stroke="#FF5F15" '
        'stroke-width="9" stroke-linecap="round"/></svg>')

SHARE = '<div class=pill data-w="{cue}" style="position:absolute;left:{x}px;top:{y}px;background:#FF5F15;font-size:44px">Send this to a friend ➜</div>'
