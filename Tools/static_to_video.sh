#!/bin/zsh
# Turn a finished static ad into a short video for Meta video-only placements
# (Reels, in-stream, Audience Network rewarded video). Slow push-in, real image
# only (no AI morphing), silent track so Meta can add licensed music.
# Usage: Tools/static_to_video.sh IN.png OUT.mp4 [WxH] [seconds]
#   WxH defaults to 1080x1920; seconds to 10.
set -e
IN="$1"; OUT="$2"; SIZE="${3:-1080x1920}"; SEC="${4:-10}"
W="${SIZE%x*}"; H="${SIZE#*x}"; FPS=30; N=$((SEC*FPS))
ffmpeg -y -loglevel error -loop 1 -i "$IN" -f lavfi -i anullsrc=r=48000:cl=stereo -t "$SEC" \
  -filter_complex "[0:v]scale=${W}*3:${H}*3,zoompan=z='1+0.06*on/${N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=${N}:s=${W}x${H}:fps=${FPS},fade=t=in:st=0:d=0.4,format=yuv420p[v]" \
  -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 18 -c:a aac -b:a 128k -shortest -movflags +faststart "$OUT"
echo "saved $OUT"
