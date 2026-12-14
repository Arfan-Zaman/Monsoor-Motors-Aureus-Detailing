"""Put flat billboard artwork onto a photo of a billboard, keeping the photo's light.
Usage: python -I billboard_artwork_swap.py PHOTO ARTWORK OUT  x1,y1 x2,y2 x3,y3 x4,y4
Corners = billboard face in PHOTO: top-left, top-right, bottom-right, bottom-left.
Tip: render the artwork from the vector PDF: pdftoppm -png -scale-to-x 6000 -scale-to-y -1 -singlefile art.pdf art
Brand colours are kept exactly; only the photo's brightness falloff is applied (never a per-channel colour gain:
it turned navy green on 15 Dec 2026)."""
import sys, cv2, numpy as np
photo, artp, out = sys.argv[1:4]
dst = np.float32([[float(v) for v in p.split(',')] for p in sys.argv[4:8]])
bg = cv2.imread(photo).astype(np.float32)/255; h, w = bg.shape[:2]
art = cv2.imread(artp).astype(np.float32)/255; ah, aw = art.shape[:2]
M = cv2.getPerspectiveTransform(np.float32([[0,0],[aw,0],[aw,ah],[0,ah]]), dst)
wa = cv2.warpPerspective(art, M, (w,h), flags=cv2.INTER_AREA if aw > 4000 else cv2.INTER_LINEAR)
mask = cv2.GaussianBlur(cv2.warpPerspective(np.ones((ah,aw),np.float32), M, (w,h)), (0,0), 0.8)[...,None]
inside = mask[...,0] > 0.99
V = bg.max(2)  # light falloff measured from the old face's orange areas only
hsv = cv2.cvtColor((bg*255).astype(np.uint8), cv2.COLOR_BGR2HSV)
inside = inside & (cv2.inRange(hsv,(5,150,150),(22,255,255)) > 0)
shade = cv2.GaussianBlur(V*inside,(0,0),120)/(cv2.GaussianBlur(inside.astype(np.float32),(0,0),120)+1e-4)
shade = np.clip(shade/np.median(shade[inside]), 0.8, 1.15)[...,None]
new = cv2.GaussianBlur(np.clip(wa*shade,0,1),(0,0),0.6)
new = np.clip(new + np.random.default_rng(1).normal(0,0.008,new.shape).astype(np.float32), 0, 1)
cv2.imwrite(out, ((bg*(1-mask)+new*mask)*255+0.5).astype(np.uint8))
