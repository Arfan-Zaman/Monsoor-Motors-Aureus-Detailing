"""2x AI upscale of footage frames with Real-ESRGAN general v3 (SRVGGNetCompact x4, then Lanczos down to 2x).
Usage: python upscale.py model.pth in_dir out_dir [start] [end] [blend]"""
import sys, os, glob, time
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image

class SRVGGNetCompact(nn.Module):
    def __init__(self, num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=32, upscale=4):
        super().__init__()
        self.upscale = upscale
        self.body = nn.ModuleList([nn.Conv2d(num_in_ch, num_feat, 3, 1, 1), nn.PReLU(num_parameters=num_feat)])
        for _ in range(num_conv):
            self.body.append(nn.Conv2d(num_feat, num_feat, 3, 1, 1)); self.body.append(nn.PReLU(num_parameters=num_feat))
        self.body.append(nn.Conv2d(num_feat, num_out_ch * upscale * upscale, 3, 1, 1))
        self.upsampler = nn.PixelShuffle(upscale)
    def forward(self, x):
        out = x
        for m in self.body: out = m(out)
        return self.upsampler(out) + F.interpolate(x, scale_factor=self.upscale, mode='nearest')

model_path, in_dir, out_dir = sys.argv[1:4]
start = int(sys.argv[4]) if len(sys.argv) > 4 else 0
end = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
blend = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0     # 1 = all AI, lower mixes in the plain enlargement
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
sd = torch.load(model_path, map_location='cpu', weights_only=True)
sd = sd.get('params_ema', sd.get('params', sd))
net = SRVGGNetCompact(); net.load_state_dict(sd, strict=True); net.eval().to(dev)
HALF = os.environ.get("HALF") == "1"
if HALF: net.half()
os.makedirs(out_dir, exist_ok=True)
files = sorted(glob.glob(os.path.join(in_dir, 'f_*.jpg')))[start:end]
t0 = time.time()
with torch.no_grad():
    for i, f in enumerate(files):
        out_path = os.path.join(out_dir, os.path.basename(f))
        if os.path.exists(out_path): continue
        im = Image.open(f).convert('RGB'); w, h = im.size
        x = torch.from_numpy(np.asarray(im)).to(dev).permute(2, 0, 1).float().div(255).unsqueeze(0)
        halves = []
        for part in (x[:, :, : h // 2 + 16], x[:, :, h // 2 - 16:]):          # two halves with overlap, to bound memory
            halves.append(net(part.half() if HALF else part).float().clamp(0, 1))
        y = torch.cat([halves[0][:, :, : (h // 2) * 4], halves[1][:, :, 16 * 4:]], dim=2)
        y = F.interpolate(y, size=(h * 2, w * 2), mode='bicubic', antialias=True, align_corners=False).clamp(0, 1)
        if blend < 1:
            base = F.interpolate(x, size=(h * 2, w * 2), mode='bicubic', align_corners=False).clamp(0, 1)
            y = blend * y + (1 - blend) * base
        Image.fromarray((y[0].permute(1, 2, 0).cpu().numpy() * 255 + .5).astype(np.uint8)).save(out_path, quality=95, subsampling=0)
        if i % 25 == 0: print(f'{i}/{len(files)} {time.time() - t0:.0f}s', flush=True)
print('done', len(files), f'{time.time() - t0:.0f}s')
