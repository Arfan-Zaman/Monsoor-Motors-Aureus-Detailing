"""New sign install -> 10 s 1080x1920 reel, both shots full frame, music: Hymn to the Dawn (Scott Buckley, CC BY 4.0).
Inputs are the Real-ESRGAN upscales from Tools/upscale_video.py (b at 1080x1920, a at 4096x2304). Light AWB + exposure fix, natural sound, Monsoor end card.
Usage: python -I make_reel.py <vertical_install.mp4> <horizontal_finished.mp4> <music.mp3> <workdir> [music_start_s]"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
B, A, MUS, W = sys.argv[1], sys.argv[2], sys.argv[3], pathlib.Path(sys.argv[4]); MST = float(sys.argv[5]) if len(sys.argv) > 5 else 283.55; W.mkdir(parents=True, exist_ok=True)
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

# colour: sky-referenced AWB at 60% strength, paving saturation matched between clips, no crushing
GB = "colorchannelmixer=rr=1.036:bb=0.968,eq=contrast=1.03:gamma=1.06:saturation=0.93,setsar=1,fps=30,format=yuv420p"
GA = "colorchannelmixer=rr=1.032:gg=1.007:bb=0.965,eq=contrast=1.04:saturation=1.10"
fc = f"""
[0:v]trim=0.3:3.6,setpts=PTS-STARTPTS,{GB}[v1];
[0:v]trim=7.0:9.4,setpts=PTS-STARTPTS,{GB}[v2];
[1:v]trim=0.4:3.6,setpts=PTS-STARTPTS,{GA},crop=1296:2304:'160+t*188':0,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[v3a];
[v3a][4:v]overlay=0:0:shortest=1:enable='gte(t,0.5)'[v3];
[v1][v2][v3]concat=n=3:v=1:a=0[vm];
[vm][3:v]overlay=0:0:shortest=1,format=yuv420p,settb=AVTB[vmw];
[2:v]loop=-1:1:0,trim=0:1.4,setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p,settb=AVTB[ec];
[vmw][ec]xfade=transition=fade:duration=0.3:offset=8.6[v];
[0:a]atrim=0.3:3.6,asetpts=PTS-STARTPTS,afade=t=out:st=3.25:d=0.05[a1];
[0:a]atrim=7.0:9.4,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=2.35:d=0.05[a2];
[1:a]atrim=0.4:3.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a3];
[a1][a2][a3]concat=n=3:v=0:a=1,apad,atrim=0:10,afade=t=out:st=8.6:d=0.6,volume=0.22[site];
[5:a]atrim={MST}:{MST+10},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=9.0:d=1.0[mus];
[mus][site]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.0[a]"""
out = W/"reel.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",B,"-i",A,"-loop","1","-i",str(W/"endcard.png"),
  "-loop","1","-i",str(W/"watermark.png"),"-loop","1","-i",str(W/"label.png"),"-i",MUS,
  "-filter_complex",fc,"-map","[v]","-map","[a]","-t","10",
  "-c:v","libx264","-preset","slow","-crf","17","-profile:v","high","-pix_fmt","yuv420p",
  "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(out)], check=True)
print(out)
