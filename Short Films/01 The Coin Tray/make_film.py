"""Cut "The Coin Tray": eight clips, natural sound, piano score, Monsoor banner end card.

Run:  /opt/miniconda3/bin/python -I "Short Films/01 The Coin Tray/make_film.py"
Reads clips/shotNN*.mp4 and audio/score.wav; writes The-Coin-Tray.mp4 (1080x1920, 24 fps).
"""
import subprocess, pathlib
D = pathlib.Path(__file__).resolve().parent
ROOT = D.parents[1]
BANNER = ROOT / "Facebook/Cover Photos/Cover Photo 1.png"
# (file, start, length) — real speed, never retimed
CUTS = [("shot01-test.mp4", 0.0, 7.0), ("shot02.mp4", 0.0, 4.0), ("shot03.mp4", 0.0, 6.0), ("shot04.mp4", 0.0, 7.0),
        ("shot05.mp4", 0.0, 8.0), ("shot06.mp4", 0.0, 7.0), ("shot07.mp4", 0.0, 8.0), ("shot08.mp4", 0.0, 10.0)]
END = 3.0
SFX_DB, MUSIC_DB = -9, -4


def main():
    cmd, fc, v, a = ["ffmpeg", "-y", "-v", "error"], [], [], []
    for i, (f, ss, t) in enumerate(CUTS):
        cmd += ["-ss", str(ss), "-t", str(t), "-i", str(D / "clips" / f)]
        fc.append(f"[{i}:v]scale=1080:1920:flags=lanczos,fps=24,setsar=1,format=yuv420p[v{i}]")
        fc.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={SFX_DB}dB,"
                  f"afade=t=in:d=0.15,afade=t=out:st={t - 0.25}:d=0.25,apad=whole_dur={t},atrim=0:{t}[a{i}]")
        v.append(f"[v{i}]"); a.append(f"[a{i}]")
    n = len(CUTS)
    cmd += ["-loop", "1", "-t", str(END), "-i", str(BANNER), "-i", str(D / "audio/score.wav")]
    fc.append(f"color=c=0x0F2747:s=1080x1920:r=24:d={END}[bg];[{n}:v]scale=1080:-2:flags=lanczos[bn];"
              f"[bg][bn]overlay=0:(H-h)/2,fade=t=in:d=0.5,setsar=1,format=yuv420p[v{n}]")
    fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{END}[a{n}]")
    v.append(f"[v{n}]"); a.append(f"[a{n}]")
    fc.append("".join(v) + f"concat=n={n + 1}:v=1:a=0[vout]")
    fc.append("".join(a) + f"concat=n={n + 1}:v=0:a=1[sfx]")
    fc.append(f"[{n + 1}:a]volume={MUSIC_DB}dB[mu];[sfx][mu]amix=inputs=2:duration=first:normalize=0,"
              f"loudnorm=I=-15:TP=-1.5:LRA=11[aout]")
    out = D / "The-Coin-Tray.mp4"
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "23",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(out.name)


if __name__ == "__main__":
    main()
