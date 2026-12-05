"""Convert the full-size RGB banner (100 dpi TIFF) to print CMYK (Coated FOGRA39) without dull colours.
Perceptual + black-point compensation, then: oranges pushed to full yellow (no cyan/black in them),
total ink capped at 300% (outdoor vinyl) by taking yellow out of the dark navies first, so they stay blue.
Usage: python -I make_cmyk.py in_rgb.tif out_cmyk.tif soft_proof.png"""
import sys, numpy as np
from PIL import Image, ImageCms
Image.MAX_IMAGE_PIXELS = None
src_p, out_p, proof_p = sys.argv[1:4]
FOGRA = '/Applications/Affinity.app/Contents/Resources/CoatedFOGRA39.icc'
srgb = ImageCms.createProfile('sRGB'); cmyk = ImageCms.getOpenProfile(FOGRA)
fwd = ImageCms.buildTransform(srgb, cmyk, 'RGB', 'CMYK', renderingIntent=ImageCms.Intent.PERCEPTUAL, flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
back = ImageCms.buildTransform(cmyk, srgb, 'CMYK', 'RGB', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
im = Image.open(src_p).convert('RGB'); W, H = im.size
out = Image.new('CMYK', (W, H)); proof = Image.new('RGB', (W // 8, H // 8))
for y in range(0, H, 1024):
    band = im.crop((0, y, W, min(H, y + 1024)))
    a = np.asarray(ImageCms.applyTransform(band, fwd)).astype(np.int32)
    C, M, Y, K = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    rgb = np.asarray(band).astype(np.int32); r, g, bl = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    org = (r > g) & (g >= bl) & (r - bl > 90)                   # orange and copper (by screen colour)
    C[org] = 0                                                  # cyan in orange = mud
    K[org] = (K[org] * 0.6).astype(np.int32)
    Y[org] = np.minimum(255, (Y[org] * 1.10).astype(np.int32))
    cap = int(3.00 * 255); tac = C + M + Y + K; ex = np.maximum(0, tac - cap)
    dy = np.minimum(ex, np.maximum(0, Y - 60)); Y -= dy; ex -= dy   # take yellow out of navies first
    dm = np.minimum(ex, np.maximum(0, M - 150)); M -= dm; ex -= dm
    K -= np.minimum(ex, K)
    b = Image.fromarray(np.stack([C, M, Y, K], -1).clip(0, 255).astype(np.uint8), 'CMYK')
    out.paste(b, (0, y))
    proof.paste(ImageCms.applyTransform(b, back).resize((W // 8, b.height // 8)), (0, y // 8))
out.save(out_p, compression='tiff_lzw', dpi=(100, 100), icc_profile=cmyk.tobytes())
proof.save(proof_p)
s = np.asarray(out.resize((W // 16, H // 16))).astype(int).sum(-1)
print('saved', out.size, 'max ink % (sampled):', round(s.max() / 2.55))
