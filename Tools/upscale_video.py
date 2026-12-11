"""AI-upscale a low-res video (e.g. WhatsApp copies) 4x with Real-ESRGAN, locally on the Mac GPU.

Usage:
  /opt/miniconda3/bin/python -I Tools/upscale_video.py IN.mp4 OUT.mp4 [--model PATH] [--size WxH] [--denoise]

- Model: realesr-general-x4v3.pth (official Real-ESRGAN release v0.2.5.0). Needs `pip install spandrel`.
- --size scales the 4x result down to WxH (lanczos) before encoding; default keeps the full 4x size.
- --denoise runs a light hqdn3d first to calm WhatsApp compression blocks.
- Audio is copied unchanged. Output is near-lossless (CRF 12) for further editing.
"""
import argparse, json, subprocess, sys, time
import numpy as np, torch, spandrel

p = argparse.ArgumentParser()
p.add_argument("inp"); p.add_argument("out")
p.add_argument("--model", default="/private/tmp/claude-501/s/145940428583/scratchpad/models/realesr-general-x4v3.pth")
p.add_argument("--size", default=None)
p.add_argument("--denoise", action="store_true")
a = p.parse_args()

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
    "stream=width,height,r_frame_rate", "-of", "json", a.inp], capture_output=True, text=True).stdout)["streams"][0]
w, h, fps = info["width"], info["height"], info["r_frame_rate"]
dev = "mps" if torch.backends.mps.is_available() else "cpu"
model = spandrel.ModelLoader().load_from_file(a.model).model.eval().to(dev)
S = 4
pre = ["-vf", "hqdn3d=1.5:1.5:3:3"] if a.denoise else []
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.inp, *pre, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
vf = f"scale={a.size.replace('x', ':')}:flags=lanczos," if a.size else ""
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w*S}x{h*S}",
    "-r", fps, "-i", "-", "-i", a.inp, "-map", "0:v", "-map", "1:a?", "-vf", vf + "format=yuv420p",
    "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
n, t0, fb = 0, time.time(), w * h * 3
with torch.inference_mode():
    while True:
        buf = dec.stdout.read(fb)
        if len(buf) < fb: break
        x = torch.from_numpy(np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()).to(dev)
        x = x.permute(2, 0, 1).unsqueeze(0).float() / 255
        y = model(x).clamp(0, 1).mul(255).round().byte()[0].permute(1, 2, 0).cpu().numpy()
        enc.stdin.write(y.tobytes()); n += 1
        if n % 50 == 0: print(f"{n} frames, {n/(time.time()-t0):.1f} fps", file=sys.stderr)
enc.stdin.close(); enc.wait(); dec.wait()
print(f"done: {n} frames -> {a.out}")
