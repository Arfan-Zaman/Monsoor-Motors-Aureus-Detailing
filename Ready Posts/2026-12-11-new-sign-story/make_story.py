"""New sign install -> 1080x1920 story. Light AWB + exposure fix, natural sound, Monsoor end card.
Usage: python -I make_story.py <vertical_install.mp4> <horizontal_finished.mp4> <workdir>"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
B, A, W = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]); W.mkdir(parents=True, exist_ok=True)
ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT = str(ROOT/"Brand Kit/00 Fonts/Montserrat-Variable.ttf")
NAVY, ORANGE, WHITE = (15,39,71), (255,95,21), (247,245,242)
def font(sz, wt):
    f = ImageFont.truetype(FONT, sz); f.set_variation_by_axes([wt]); return f
def ctext(d, y, s, f, fill):
    w = d.textlength(s, font=f); d.text(((1080-w)/2, y), s, font=f, fill=fill)

# end card
card = Image.new("RGB", (1080,1920), NAVY); d = ImageDraw.Draw(card)
logo = Image.open(ROOT/"Brand Kit/01 Logo/Monsoor-Logo-White.png").convert("RGBA")
logo = logo.resize((760, int(760*logo.height/logo.width)), Image.LANCZOS)
card.paste(logo, ((1080-760)//2, 470), logo)
d.rectangle((490,1150,590,1156), fill=ORANGE)
ctext(d, 1200, "0434 137 393", font(76,700), WHITE)
ctext(d, 1310, "530 Albany Hwy, Victoria Park", font(40,500), WHITE)
ctext(d, 1370, "monsoormotors.com.au", font(40,500), (190,200,215))
card.save(W/"endcard.png")

# small location label for the reveal shot
lab = Image.new("RGBA", (1080,1920), (0,0,0,0)); d = ImageDraw.Draw(lab)
f = font(44,600); s = "530 Albany Hwy, Victoria Park"; tw = d.textlength(s, font=f)
x0 = (1080-tw)/2-40; d.rounded_rectangle((x0,1250,x0+tw+80,1340), 22, fill=(15,39,71,175))
d.rectangle((x0+40,1322,x0+100,1326), fill=ORANGE)
d.text((x0+40,1264), s, font=f, fill=WHITE)
wm = Image.open(ROOT/"Brand Kit/01 Logo/Watermark/Watermark-Navy.png").convert("RGBA")
wm = wm.resize((340, int(340*wm.height/wm.width)), Image.LANCZOS)
a = wm.getchannel("A").point(lambda v: int(v*0.55)); wm.putalpha(a)
wmc = Image.new("RGBA", (1080,1920), (0,0,0,0)); wmc.paste(wm, (60,270), wm); wmc.save(W/"watermark.png")
lab.save(W/"label.png")

GB = ("colorchannelmixer=rr=1.025:bb=0.975,"
      "colorlevels=rimin=0.06:gimin=0.06:bimin=0.06:rimax=0.9:gimax=0.9:bimax=0.9,"
      "eq=saturation=1.08,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,fps=30,format=yuv420p")
GA = ("colorchannelmixer=rr=0.99:gg=1.025:bb=0.99,"
      "colorlevels=romin=0.02:gomin=0.02:bomin=0.02:rimax=0.93:gimax=0.93:bimax=0.93,"
      "eq=gamma=1.04:saturation=1.06")
fc = f"""
[0:v]trim=0:4.4,setpts=PTS-STARTPTS,{GB}[v1];
[0:v]trim=6.9:10.2,setpts=PTS-STARTPTS,{GB}[v2];
[1:v]trim=0.1:5.2,setpts=PTS-STARTPTS,{GA},split[af][ab];
[ab]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.13:saturation=0.85[bg];
[af]scale=1080:-2:flags=lanczos,unsharp=5:5:0.4[fg];
[bg][fg]overlay=0:(H-h)/2-80,setsar=1,fps=30,format=yuv420p[v3a];
[v3a][4:v]overlay=0:0:shortest=1:enable='gte(t,0.6)'[v3];
[v1][v2][v3]concat=n=3:v=1:a=0[vm];
[vm][3:v]overlay=0:0:shortest=1,format=yuv420p,settb=AVTB[vmw];
[2:v]loop=-1:1:0,trim=0:3,setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p,settb=AVTB[ec];
[vmw][ec]xfade=transition=fade:duration=0.4:offset=12.4[v];
[0:a]atrim=0:4.4,asetpts=PTS-STARTPTS,afade=t=out:st=4.35:d=0.05[a1];
[0:a]atrim=6.9:10.2,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=3.25:d=0.05[a2];
[1:a]atrim=0.1:5.2,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a3];
[0:a]atrim=10.6:13.6,asetpts=PTS-STARTPTS,volume=0.6,afade=t=out:st=1.8:d=1.2[a4];
[a1][a2][a3]concat=n=3:v=0:a=1[am];
[am][a4]acrossfade=d=0.4,loudnorm=I=-16:TP=-1.5[a]"""
out = W/"story.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",B,"-i",A,"-loop","1","-i",str(W/"endcard.png"),
  "-loop","1","-i",str(W/"watermark.png"),"-loop","1","-i",str(W/"label.png"),
  "-filter_complex",fc,"-map","[v]","-map","[a]","-t","15.4",
  "-c:v","libx264","-preset","slow","-crf","17","-profile:v","high","-pix_fmt","yuv420p",
  "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(out)], check=True)
print(out)
