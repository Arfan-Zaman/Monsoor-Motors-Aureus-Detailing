"""Cut "The Coin Tray": eight clips, natural sound, piano score, story captions, Monsoor end card.

Run:  /opt/miniconda3/bin/python -I "Short Films/01 The Coin Tray/make_film.py"
Reads clips/shotNN*.mp4 and audio/score.wav; writes The-Coin-Tray.mp4 (1080x1920, 24 fps).
Captions and the end card are HTML rendered by headless Chrome (Montserrat, brand colours only).
"""
import subprocess, pathlib
D = pathlib.Path(__file__).resolve().parent
ROOT = D.parents[1]
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OV = D / "overlays"; OV.mkdir(exist_ok=True)
# (file, start, length) — real speed, never retimed
CUTS = [("shot01-test.mp4", 0.0, 7.0), ("shot02.mp4", 0.0, 4.0), ("shot03.mp4", 0.0, 6.0), ("shot04.mp4", 0.0, 7.0),
        ("shot05.mp4", 0.0, 8.0), ("shot06.mp4", 0.0, 7.0), ("shot07.mp4", 0.0, 8.0), ("shot08.mp4", 0.0, 10.0)]
# (start, end, small label, line[, top px]) on the film's clock; shot 7 text sits higher, clear of the coins
CAPS = [(0.6, 6.6, "DAY ONE", "Bringing her home."),
        (7.4, 10.7, "", "The first coin in the tray."),
        (11.4, 16.6, "YEAR 6", "School runs."),
        (17.4, 23.6, "YEAR 10", "Summers."),
        (24.4, 31.6, "YEAR 16", "Her turn to drive."),
        (32.4, 38.6, "YEAR 18", "She leaves home."),
        (39.4, 42.9, "YEAR 20", "Time to sell the car.", 700),
        (43.3, 46.7, "", "He leaves the coins<br>for the next family.", 700),
        (47.5, 51.6, "DAY ONE, AGAIN", "A new family. An empty pocket."),
        (52.0, 56.7, "", "Twenty years of loose change<br>pays for their first trip home.")]
END = 4.0
SFX_DB, MUSIC_DB = -9, -4
CSS = """@font-face{font-family:M;src:local('Montserrat')}*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Montserrat,M,sans-serif;color:#F7F5F2;overflow:hidden}"""


def png(name, body, bg):
    html = OV / f"{name}.html"
    html.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}body{{background:{bg}}}</style>{body}")
    out = OV / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--default-background-color=00000000", "--window-size=1080,1920", f"--screenshot={out}", html.as_uri()],
                   check=True, capture_output=True)
    return out


def caption(i, label, line, top=1300):
    lab = (f"<div style='font-weight:800;font-size:30px;letter-spacing:7px;color:#FF5F15;margin-bottom:14px'>{label}</div>"
           if label else "")
    return png(f"cap{i:02d}", f"""<div style='position:absolute;left:0;right:0;top:{top}px;height:260px;
      background:linear-gradient(180deg,rgba(15,39,71,0) 0%,rgba(15,39,71,.78) 28%,rgba(15,39,71,.78) 72%,rgba(15,39,71,0) 100%)'></div>
      <div style='position:absolute;left:90px;right:90px;top:{top + 52}px;height:160px;display:flex;flex-direction:column;
      justify-content:center;align-items:center;text-align:center'>{lab}
      <div style='font-weight:600;font-size:46px;line-height:1.22;text-shadow:0 2px 10px rgba(7,20,40,.6)'>{line}</div></div>""",
               "transparent")


def end_card():
    return png("end", f"""<div style='position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 38%,#17386a 0%,#0F2747 55%,#0a1c36 100%)'></div>
      <div style='position:absolute;left:0;right:0;top:470px;text-align:center'>
      <img src='{LOGO.as_uri()}' style='width:560px'>
      <div style='margin:56px auto 0;width:120px;height:6px;border-radius:3px;background:#FF5F15'></div>
      <div style='margin-top:52px;font-weight:700;font-size:52px;line-height:1.25'>Every car carries<br>a family's story.</div>
      <div style='margin-top:120px;font-weight:800;font-size:76px;letter-spacing:2px'>0434 137 393</div>
      <div style='margin-top:22px;font-weight:600;font-size:36px;color:#FF5F15'>monsoormotors.com.au</div>
      <div style='margin-top:26px;font-weight:500;font-size:28px;opacity:.8'>530 Albany Hwy, Victoria Park WA 6100<br>MV Dealership Licence MD32748</div>
      </div>""", "#0F2747")


def main():
    film = sum(t for _, _, t in CUTS)
    cmd, fc, v, a = ["ffmpeg", "-y", "-v", "error"], [], [], []
    for i, (f, ss, t) in enumerate(CUTS):
        cmd += ["-ss", str(ss), "-t", str(t), "-i", str(D / "clips" / f)]
        fc.append(f"[{i}:v]scale=1080:1920:flags=lanczos,fps=24,setsar=1,format=yuv420p[v{i}]")
        fc.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={SFX_DB}dB,"
                  f"afade=t=in:d=0.15,afade=t=out:st={t - 0.25}:d=0.25,apad=whole_dur={t},atrim=0:{t}[a{i}]")
        v.append(f"[v{i}]"); a.append(f"[a{i}]")
    n = len(CUTS)
    cmd += ["-loop", "1", "-t", str(END), "-i", str(end_card()), "-i", str(D / "audio/score.wav")]
    fc.append(f"[{n}:v]fps=24,fade=t=in:d=0.6,setsar=1,format=yuv420p[v{n}]")
    fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{END}[a{n}]")
    v.append(f"[v{n}]"); a.append(f"[a{n}]")
    fc.append("".join(v) + f"concat=n={n + 1}:v=1:a=0[base0]")
    last = "base0"
    for j, (s, e, label, line, *pos) in enumerate(CAPS):
        k = n + 2 + j
        cmd += ["-loop", "1", "-t", str(film), "-i", str(caption(j, label, line, *pos))]
        fc.append(f"[{k}:v]fps=24,format=rgba,fade=t=in:st={s}:d=0.45:alpha=1,fade=t=out:st={e - 0.45}:d=0.45:alpha=1[c{j}]")
        fc.append(f"[{last}][c{j}]overlay=0:0:enable='between(t,{s},{e})':eof_action=pass[base{j + 1}]")
        last = f"base{j + 1}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    fc.append("".join(a) + f"concat=n={n + 1}:v=0:a=1[sfx]")
    fc.append(f"[{n + 1}:a]volume={MUSIC_DB}dB,apad[mu];[sfx][mu]amix=inputs=2:duration=first:normalize=0,"
              f"loudnorm=I=-15:TP=-1.5:LRA=11[aout]")
    out = D / "The-Coin-Tray.mp4"
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "23",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(out.name)


if __name__ == "__main__":
    main()
