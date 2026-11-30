"""E01 auction sheet reel: edit the voice take and write the animation timeline.

Run:  /opt/miniconda3/bin/python -I "Education Series/E01 Auction Sheet/build_e01_timeline.py"

Input : audio/E01-voice-take1.wav (Higgsfield seed_audio job 8d43e46f, Arfan's locked voice)
Output: audio/E01-voice-edit.wav  (lead silence trimmed, short breaths added between sections)
        E01-timeline.js            (beats, panel rows and captions in final video time)

All times below are in the ORIGINAL take (seconds), taken from whisper word timings and
ffmpeg silencedetect. Cuts are only made inside real silences.
"""
import json
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "audio" / "E01-voice-take1.wav"
OUT_WAV = HERE / "audio" / "E01-voice-edit.wav"
OUT_JS = HERE / "E01-timeline.js"

LEAD_IN = 0.5          # video seconds before the first word
SPEECH_START = 3.40    # first word in the take (silence before it is trimmed)
TAKE_END = 42.73
END_HOLD = 3.4         # end card stays after the last word
# (cut point inside a silence, breath added in seconds)
BREATHS = [(6.55, 0.35), (14.95, 0.35), (26.52, 0.30), (36.60, 0.35), (40.75, 0.45)]


def to_video(o):
    """Original take time -> final video time."""
    n = LEAD_IN + (o - SPEECH_START)
    for cut, pause in BREATHS:
        if o >= cut:
            n += pause
    return round(n, 3)


# Beats: (step label, camera region, start in take, rows [(take time, key, text, warn)])
BEATS = [
    ("Auction sheet 101", "whole", SPEECH_START - 0.5, [(4.2, "8", "parts to read, top to bottom", 0)]),
    ("Step 1 · Top line", "top", 6.60, [
        (7.43, "MODEL", "Make, model and chassis code", 0),
        (8.15, "H30", "= 2018 (Heisei era)", 0),
        (9.40, "R2", "= 2020 (Reiwa era)", 0),
        (10.40, "FA · CA", "Floor auto · column auto", 0),
        (11.26, "F5", "5-speed manual (F6 = 6-speed)", 0)]),
    ("Step 2 · Kilometres", "km", 12.50, [
        (12.64, "48,210", "Kilometres on the sheet", 0),
        (13.14, "# $ *", "Beside the km = not confirmed by the auction", 1)]),
    ("Step 3 · Overall grade", "grade", 14.95, [
        (16.44, "S", "Under 1 year · under 10,000 km", 0),
        (16.75, "6", "Under 3 years · under 30,000 km", 0),
        (17.19, "5", "Under 50,000 km · near perfect", 0),
        (18.55, "4.5", "Under 100,000 km · slight marks", 0),
        (20.38, "4", "Under 150,000 km · no crash history", 0),
        (22.34, "3.5", "Noticeable scratches or dents", 0),
        (22.92, "3", "Many marks · needs panel and paint", 0),
        (24.40, "2", "Very poor · often rust holes", 1),
        (25.14, "1", "Modified, flood or fire damage", 1)]),
    ("Step 4 · Warning letters", "grade", 26.52, [
        (26.55, "RA", "Minor accident damage, repaired", 1),
        (27.76, "R", "Repaired accident in the structure", 1),
        (28.92, "*** 0", "Or blank: not inspected, major accident or not running", 1)]),
    ("Step 5 · Interior & exterior", "intext", 30.30, [
        (30.40, "INT", "A like new · B tidy · C stains · D tears · E bad", 0),
        (30.92, "EXT", "A pristine · B scratch under 15 cm", 0),
        (31.72, "EXT", "C under 30 cm or dents · D rust · E bad", 0)]),
    ("Step 6 · Equipment", "equip", 32.50, [
        (33.11, "AAC", "Auto air-con", 0),
        (33.45, "PS · PW", "Power steering · power windows", 0),
        (33.79, "SR", "Sunroof", 0),
        (34.28, "AW", "Alloy wheels", 0)]),
    ("Step 7 · Inspector notes", "notes", 34.70, [
        (34.76, "NOTES", "Handwritten, in Japanese", 0),
        (35.64, "!", "Often the most important part: get them translated", 1)]),
    ("Step 8 · Car map", "map", 36.60, [
        (37.13, "A · U", "Scratch · dent", 0),
        (38.09, "W · S", "Wavy panel (repair) · rust", 0),
        (38.88, "XX", "Panel replaced · X = needs replacing", 1),
        (39.86, "1 → 3", "Size: 1 small, 3 big", 0),
        (40.35, "MORE", "B dent+scratch · E dimples · C corrosion · Y crack · P paint · H faded · G glass chip", 0)]),
    ("", "whole", 40.90, []),  # end card
]

# Captions: (take time, text). Each shows until the next one starts.
CAPTIONS = [
    (3.45, "How to read a Japanese auction sheet,"), (5.43, "box by box."),
    (6.83, "Top line: model and year."), (8.11, "H30 is 2018,"), (9.40, "R2 is 2020."),
    (10.40, "FA means auto,"), (11.26, "F5 a five-speed manual."),
    (12.55, "Kilometres."), (13.14, "A hash, dollar or star"), (14.18, "means not confirmed."),
    (15.12, "The big number is the grade."), (16.44, "S and 6: almost new."),
    (17.19, "5: under 50,000 k’s."), (18.55, "4.5: under 100,000."), (20.38, "4: under 150,000,"),
    (21.93, "no crash."), (22.34, "3.5 and 3:"), (23.09, "more dents and scratches."),
    (24.40, "2: very poor."), (25.14, "1: modified, flood or fire."),
    (26.55, "RA: minor accident, repaired."), (27.76, "R: structural repair."),
    (28.92, "Stars or a zero:"), (29.69, "not graded."),
    (30.40, "Interior and exterior letters:"), (31.72, "A is best, E is worst."),
    (32.59, "Equipment:"), (33.11, "AAC air-con,"), (33.79, "SR sunroof, AW alloys."),
    (34.76, "Handwritten notes?"), (35.64, "Get them translated."),
    (36.70, "Car map:"), (37.13, "A scratch, U dent,"), (38.09, "W repair, S rust,"),
    (38.88, "XX replaced."), (39.86, "1 small, 3 big."),
    (41.00, "Save this for your"), (41.87, "next Japanese import."), (TAKE_END, ""),
]


def build_audio():
    edges = [SPEECH_START] + [c for c, _ in BREATHS] + [TAKE_END]
    parts, labels = [], []
    filt = []
    for i in range(len(edges) - 1):
        filt.append(f"[0:a]atrim={edges[i]}:{edges[i+1]},asetpts=PTS-STARTPTS[s{i}]")
        labels.append(f"[s{i}]")
        if i < len(BREATHS):
            filt.append(f"anullsrc=r=48000:cl=mono,atrim=0:{BREATHS[i][1]}[p{i}]")
            labels.append(f"[p{i}]")
    filt.append(f"anullsrc=r=48000:cl=mono,atrim=0:{LEAD_IN}[lead]")
    chain = "[lead]" + "".join(labels)
    filt.append(f"{chain}concat=n={len(labels) + 1}:v=0:a=1[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-filter_complex", ";".join(filt),
                    "-map", "[out]", "-ac", "1", "-ar", "48000", str(OUT_WAV)], check=True)


def build_timeline():
    beats = []
    for i, (step, region, start, rows) in enumerate(BEATS):
        s = 0.0 if i == 0 else to_video(start)
        beats.append({"step": step, "r": region, "s": s,
                      "rows": [[round(to_video(t) - s, 3), k, txt, w] for t, k, txt, w in rows],
                      "end": step == ""})
    total = round(to_video(TAKE_END) + END_HOLD, 2)
    for i, b in enumerate(beats):
        b["e"] = beats[i + 1]["s"] if i + 1 < len(beats) else total
    caps = [[to_video(t), txt] for t, txt in CAPTIONS]
    data = {"total": total, "beats": beats, "captions": caps}
    OUT_JS.write_text("// Generated by build_e01_timeline.py. Do not edit by hand.\nwindow.TIMELINE = "
                      + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    return total


if __name__ == "__main__":
    build_audio()
    total = build_timeline()
    print(f"voice edit: {OUT_WAV.name}  video length: {total} s")
