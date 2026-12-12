"""Car Smarts E05 builder: writes index.html, captions, header and end card from one beat table.

Run:  /opt/miniconda3/bin/python -I tools/build.py            (estimated timing)
      /opt/miniconda3/bin/python -I tools/build.py --audio    (timing from audio/NN.wav lengths)

Each line is one narration clip audio/01.wav ... audio/11.wav (preset narrator 30fc8796).
<b>word</b> in a line is shown in orange. The road scene reads the beat times from the B literal
in compositions/road.html, which this script rewrites.
"""
import json, re, sys, wave
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

LINES = [  # (beat key, caption, spoken text)
    ("s1", "Stuck behind a truck, and a gap opens on its left. <b>Free lane, right?</b>",
           "Stuck behind a truck, and a gap opens on its left. Free lane, right?"),
    ("s2", "<b>Wrong.</b> You just drove into the most dangerous spot on the road.",
           "Wrong. You just drove into the most dangerous spot on the road."),
    ("s3", "<b>Rewind.</b> See that blinker? It's turning left.",
           "Rewind. See that blinker? It's turning left."),
    ("s4", "Too long to turn tight, it <b>swings out right</b> first. That's your gap.",
           "Too long to turn tight, it swings out right first. That's your gap."),
    ("s5", "And from the cab? You've vanished. You're in its <b>blind spot</b>.",
           "And from the cab? You've vanished. You're in its blind spot."),
    ("s6", "If you can't see the driver in their <b>mirror</b>, they can't see you.",
           "If you can't see the driver in their mirror, they can't see you."),
    ("s7", "Now it turns, and the trailer's <b>back wheels cut right across the gap</b>.",
           "Now it turns, and the trailer's back wheels cut right across the gap."),
    ("s8", "That gap was never yours. It's the truck's <b>turning space</b>.",
           "That gap was never yours. It's the truck's turning space."),
    ("s9", "So when a truck's indicating, <b>hang back</b>. Even the sign says so.",
           "So when a truck's indicating, hang back. Even the sign says so."),
    ("s10", "Give it room. Let it finish. <b>Then go.</b>",
            "Give it room. Let it finish. Then go."),
    ("s11", "", "Know a new driver? Send them this."),
]
LEAD, GAP, REWIND, TAKETWO, ENDCARD = 0.3, 0.32, 1.15, 1.0, 4.6


def durations(use_audio):
    out = []
    for i, (_, _, spoken) in enumerate(LINES, 1):
        f = HERE / f"audio/{i:02d}.wav"
        if use_audio and f.exists():
            with wave.open(str(f)) as w:
                out.append(w.getnframes() / w.getframerate())
        else:
            out.append(0.35 + len(spoken.split()) / 3.1)
    return out


def beats(d):
    B, t = {}, LEAD
    for i, (k, _, _) in enumerate(LINES):
        if k == "s3":            # the rewind plays under the start of "Rewind."
            B["rw"] = t
            t += 0.55
        if k == "s9":
            B["tt"] = t
            t += TAKETWO
        if k == "s11":
            B["end"] = t
        B[k] = round(t, 3)
        t += d[i] + GAP
    B["total"] = round(t + 2.9, 3)
    return {k: round(v, 3) for k, v in B.items()}


def words_html(cap):
    out, bold = [], False
    for tok in cap.split():
        b = bold or "<b>" in tok
        if "<b>" in tok and "</b>" not in tok: bold = True
        if "</b>" in tok: bold = False
        w = tok.replace("<b>", "").replace("</b>", "")
        out.append(f'<span class="w{" k" if b else ""}">{w}</span>')
    return " ".join(out)


def load_words():
    f = HERE / "words.json"
    return json.loads(f.read_text()) if f.exists() else None


def sub_chunks(B, W):
    """Bottom subtitles: up to 3 words, break after . , ? ! ; times from words.json."""
    out = []
    keys = [k for k, _, _ in LINES if k != "s11"]
    for li, k in enumerate(keys):
        ws = [(w["w"], B[k] + w["t0"], B[k] + w["t1"]) for w in W[k]]
        chunks, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) == 3 or w[0][-1] in ".,?!":
                chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        nxt_line = B[keys[li + 1]] if li + 1 < len(keys) else B["end"] - 0.25
        for ci, c in enumerate(chunks):
            st = c[0][1] - 0.06
            en = chunks[ci + 1][0][1] - 0.06 if ci + 1 < len(chunks) else min(c[-1][2] + 0.45, nxt_line - 0.05)
            out.append((f"{k}-{ci}", st, max(en, st + 0.3), c))
    return out


def srt(B, W):
    def ts(t):
        ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s_, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s_:02d},{ms:03d}"
    cues = []
    for k, _, _ in LINES:
        ws = W[k]; cur = []
        for w in ws:
            cur.append(w)
            if w["w"][-1] in ".?!":
                cues.append((B[k] + cur[0]["t0"], B[k] + cur[-1]["t1"] + 0.3, " ".join(x["w"] for x in cur))); cur = []
        if cur: cues.append((B[k] + cur[0]["t0"], B[k] + cur[-1]["t1"] + 0.3, " ".join(x["w"] for x in cur)))
    lines = []
    for i, (a, b, t) in enumerate(cues, 1):
        if i < len(cues): b = min(b, cues[i][0] - 0.02)
        lines += [str(i), f"{ts(a)} --> {ts(b)}", t, ""]
    return "\n".join(lines)


def captions(B, d):
    groups, js = [], []
    for i, (k, cap, _) in enumerate(LINES):
        if not cap: continue
        st = B[k]
        nxt = [B[x] for x in ("rw", "tt", "end") if B[x] > st] + [B[LINES[i + 1][0]] if i + 1 < len(LINES) else B["end"]]
        en = min(nxt) - 0.04
        if k == "s1": st = 0.0
        groups.append(f'<div id="cap-{k}" class="clip cap" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="1">'
                      f'<p>{words_html(cap)}</p></div>')
        n = len(words_html(cap).split('class="w')) - 1
        js.append(f'  tl.fromTo("#cap-{k} p", {{opacity: {1 if k == "s1" else 0}, y: {0 if k == "s1" else 26}}}, {{opacity: 1, y: 0, duration: 0.32, ease: "power3.out"}}, {st:.3f});\n' +
                  ('' if k == "s1" else f'  tl.fromTo("#cap-{k} .w", {{opacity: 0.28}}, {{opacity: 1, duration: 0.12, ease: "none", stagger: {d[i] / max(1, n) * 0.92:.3f}}}, {st + 0.05:.3f});'))
    W = load_words()
    if W:
        for cid, st, en, c in sub_chunks(B, W):
            spans = "".join(f'<span class="sw" id="sub-{cid}-{j}">{w[0]}</span>' for j, w in enumerate(c))
            groups.append(f'<div id="sub-{cid}" class="clip sub" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="2"><p>{spans}</p></div>')
            if cid.endswith("-0"):
                js.append(f'  tl.fromTo("#sub-{cid} p", {{opacity: 0, y: 16, scale: 0.94}}, {{opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "power3.out"}}, {st:.3f});')
            for j, w in enumerate(c):
                off = c[j + 1][1] if j + 1 < len(c) else en
                js.append(f'  tl.fromTo("#sub-{cid}-{j}", {{color: "#F7F5F2", scale: 1}}, {{color: "#FF5F15", scale: 1.06, duration: 0.07, ease: "power2.out", immediateRender: false}}, {w[1]:.3f});')
                js.append(f'  tl.to("#sub-{cid}-{j}", {{color: "#F7F5F2", scale: 1, duration: 0.1, ease: "power2.out"}}, {max(w[1] + 0.08, off - 0.02):.3f});')
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .sub {{ position: absolute; left: 80px; right: 80px; top: 1300px; height: 120px; display: flex; align-items: center; justify-content: center; }}
    .sub p {{ display: inline-block; padding: 14px 30px; border-radius: 24px; background: #0F2747E8; box-shadow: 0 10px 30px #030B1766; font-family: Montserrat, sans-serif; font-weight: 800; font-size: 52px; line-height: 1.15; color: #F7F5F2; text-align: center; white-space: nowrap; }}
    .sub .sw {{ display: inline-block; margin: 0 0.13em; }}
    .cap {{ position: absolute; left: 110px; right: 110px; top: 468px; height: 250px; display: flex; align-items: flex-start; justify-content: center; }}
    .cap p {{ font-family: Montserrat, sans-serif; font-weight: 800; font-size: 56px; line-height: 1.17; color: #F7F5F2; text-align: center; letter-spacing: -0.5px; text-wrap: balance; }}
    .cap .w {{ display: inline-block; }}
    .cap .k {{ color: #FF5F15; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    {chr(10).join('    ' + g for g in groups)}
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
  window.__timelines["captions"] = tl;
  </script>
</template>
"""


def header(B):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #hd-shade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 830px; background: linear-gradient(180deg, #0F2747 0%, #0F2747 82%, #0F274700 100%); }}
    #hd-logo {{ position: absolute; left: 118px; top: 326px; height: 86px; }}
    #hd-tag {{ position: absolute; right: 118px; top: 333px; height: 72px; padding: 0 30px; display: flex; align-items: center; border: 4px solid #FF5F15; border-radius: 40px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 34px; letter-spacing: 5px; color: #F7F5F2; }}
    .hd-badge {{ position: absolute; left: 0; right: 0; top: 960px; display: flex; justify-content: center; }}
    .hd-badge div {{ display: flex; align-items: center; gap: 18px; padding: 22px 42px; border-radius: 60px; background: #F7F5F2; color: #0F2747; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 54px; letter-spacing: 6px; box-shadow: 0 18px 50px #030B1780; }}
    #hd-sign {{ position: absolute; left: 0; right: 0; top: 760px; display: flex; justify-content: center; }}
    #hd-sign-in {{ display: flex; flex-direction: column; align-items: center; padding: 18px 40px; background: #FFD21A; border: 6px solid #111; border-radius: 10px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 50px; line-height: 1.12; color: #111; letter-spacing: 1px; box-shadow: 0 20px 50px #030B1799; }}
    .hd-badge svg {{ width: 64px; height: 44px; }}
  </style>
  <div id="root" data-composition-id="header" data-width="1080" data-height="1920">
    <div id="hd-shade"></div>
    <img id="hd-logo" src="assets/logo-white.png" alt="Monsoor Motors" />
    <div id="hd-tag">CAR SMARTS</div>
    <div id="hd-rw" class="clip hd-badge" data-start="{B['rw']:.3f}" data-duration="{B['s3'] + 0.45 - B['rw']:.3f}" data-track-index="1">
      <div><svg viewBox="0 0 64 44"><path d="M30 4 L4 22 L30 40 Z M60 4 L34 22 L60 40 Z" fill="#FF5F15"/></svg>REWIND</div>
    </div>
    <div id="hd-sign" class="clip" data-start="{B['s9'] + 1.5:.3f}" data-duration="{B['s10'] - B['s9'] - 1.3:.3f}" data-track-index="2">
      <div id="hd-sign-in"><span>DO NOT OVERTAKE</span><span>TURNING VEHICLE</span></div>
    </div>
    <div id="hd-tt" class="clip hd-badge" data-start="{B['tt']:.3f}" data-duration="{B['s9'] + 0.8 - B['tt']:.3f}" data-track-index="1">
      <div><svg viewBox="0 0 64 44"><path d="M8 22 L24 38 L56 6" fill="none" stroke="#FF5F15" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>TAKE TWO</div>
    </div>
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#hd-rw div", {{opacity: 0, scale: 0.6}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)"}}, {B['rw']:.3f});
  tl.to("#hd-rw div", {{opacity: 0, scale: 0.9, duration: 0.25, ease: "power2.in"}}, {B['s3'] + 0.15:.3f});
  tl.fromTo("#hd-tt div", {{opacity: 0, scale: 0.6}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)"}}, {B['tt']:.3f});
  tl.to("#hd-tt div", {{opacity: 0, scale: 0.9, duration: 0.25, ease: "power2.in"}}, {B['s9'] + 0.5:.3f});
  tl.fromTo("#hd-sign-in", {{opacity: 0, scale: 0.5, rotation: -4}}, {{opacity: 1, scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2)"}}, {B['s9'] + 1.5:.3f});
  tl.to("#hd-sign-in", {{opacity: 0, y: -20, duration: 0.25, ease: "power2.in"}}, {B['s10'] - 0.05:.3f});
  window.__timelines["header"] = tl;
  </script>
</template>
"""


def endcard(dur, line_d):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; background: #0F2747; font-family: Montserrat, sans-serif; color: #F7F5F2; }}
    #ec-dots {{ position: absolute; inset: 0; background-image: radial-gradient(#F7F5F212 2px, transparent 2.5px); background-size: 54px 54px; }}
    #ec-glow {{ position: absolute; left: 90px; top: 520px; width: 900px; height: 900px; border-radius: 50%; background: radial-gradient(#1B4A8580, #0F274700 70%); }}
    #ec-kick {{ position: absolute; left: 0; right: 0; top: 430px; text-align: center; font-weight: 800; font-size: 32px; letter-spacing: 8px; color: #FF5F15; }}
    #ec-h1 {{ position: absolute; left: 120px; right: 120px; top: 500px; text-align: center; font-weight: 900; font-size: 86px; line-height: 1.08; letter-spacing: -1.5px; }}
    #ec-h1 b {{ color: #FF5F15; font-weight: 900; }}
    #ec-logo {{ position: absolute; left: 310px; top: 770px; width: 460px; }}
    #ec-phone {{ position: absolute; left: 0; right: 0; top: 1215px; display: flex; justify-content: center; }}
    #ec-phone div {{ padding: 20px 46px; border-radius: 60px; background: #FF5F15; color: #0F2747; font-weight: 900; font-size: 52px; letter-spacing: 2px; }}
    #ec-web {{ position: absolute; left: 0; right: 0; top: 1335px; text-align: center; font-weight: 700; font-size: 34px; letter-spacing: 1px; opacity: 0.85; }}
  </style>
  <div id="root" data-composition-id="endcard" data-width="1080" data-height="1920">
    <div id="ec-dots"></div>
    <div id="ec-glow"></div>
    <div id="ec-kick">CAR SMARTS</div>
    <div id="ec-h1">Know a new driver?<br /><b>Send them this.</b></div>
    <img id="ec-logo" src="assets/logo-stack-white.png" alt="Monsoor Motors" />
    <div id="ec-phone"><div>0434 137 393</div></div>
    <div id="ec-web">monsoormotors.com.au</div>
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#root", {{opacity: 0}}, {{opacity: 1, duration: 0.35, ease: "power2.out"}}, 0);
  tl.fromTo("#ec-kick", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 0.15);
  tl.fromTo("#ec-h1", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, 0.25);
  tl.fromTo("#ec-logo", {{opacity: 0, scale: 0.9}}, {{opacity: 1, scale: 1, duration: 0.6, ease: "power3.out"}}, {min(line_d, 2.2) + 0.3:.3f});
  tl.fromTo("#ec-phone div", {{opacity: 0, scale: 0.7}}, {{opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)"}}, {min(line_d, 2.2) + 0.6:.3f});
  tl.fromTo("#ec-web", {{opacity: 0}}, {{opacity: 0.85, duration: 0.4, ease: "power2.out"}}, {min(line_d, 2.2) + 0.8:.3f});
  window.__timelines["endcard"] = tl;
  </script>
</template>
"""


def index(B, d, audio_tags):
    end = B["end"] - 0.2
    total = B["total"]
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0F2747; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="1080" data-height="1920">
      <div id="road" data-composition-id="road" data-composition-src="compositions/road.html" data-start="0" data-duration="{end + 0.4:.3f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>
      <div id="header" data-composition-id="header" data-composition-src="compositions/header.html" data-start="0" data-duration="{end + 0.4:.3f}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{end + 0.4:.3f}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:3"></div>
      <div id="endcard" data-composition-id="endcard" data-composition-src="compositions/endcard.html" data-start="{end:.3f}" data-duration="{total - end:.3f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:4"></div>
{audio_tags}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def audio_tags(B, d):
    tags = []
    for i, (k, _, _) in enumerate(LINES, 1):
        f = HERE / f"audio/{i:02d}.wav"
        if f.exists():
            tags.append(f'      <audio id="vo{i:02d}" class="clip" src="audio/{i:02d}.wav" data-start="{B[k]:.3f}" data-duration="{d[i-1]:.3f}" data-track-index="5" data-volume="1"></audio>')
    for f in sorted((HERE / "assets/sfx").glob("*.json")) if (HERE / "assets/sfx").exists() else []:
        pass
    mus = HERE / "audio/music.wav"
    if mus.exists():
        tags.append(f'      <audio id="music" class="clip" src="audio/music.wav" data-start="0" data-duration="{B["total"]:.3f}" data-track-index="7" data-volume="1"></audio>')
    mix = HERE / "audio/sfx-bed.wav"
    if mix.exists():
        tags.append(f'      <audio id="sfxbed" class="clip" src="audio/sfx-bed.wav" data-start="0" data-duration="{B["total"]:.3f}" data-track-index="6" data-volume="1"></audio>')
    return "\n".join(tags)


def main():
    use_audio = "--audio" in sys.argv
    d = durations(use_audio)
    B = beats(d)
    (HERE / "beats.json").write_text(json.dumps({"beats": B, "durations": [round(x, 3) for x in d]}, indent=1))
    road = (HERE / "compositions/road.html").read_text()
    rb = {k: v for k, v in B.items() if k not in ("total",)}
    road = re.sub(r'(window\.__E05_BEATS \|\| )\{[^}]*\}', lambda m: m.group(1) + json.dumps(rb, separators=(",", ":")), road)
    (HERE / "compositions/road.html").write_text(road)
    (HERE / "compositions/captions.html").write_text(captions(B, d))
    if load_words():
        (HERE / "E05-Subtitles.srt").write_text(srt(B, load_words()))
    (HERE / "compositions/header.html").write_text(header(B))
    (HERE / "compositions/endcard.html").write_text(endcard(B["total"] - B["end"], d[-1]))
    (HERE / "index.html").write_text(index(B, d, audio_tags(B, d)))
    print(json.dumps(B))


if __name__ == "__main__":
    main()
