#!/bin/bash
# Builds audio/music.wav and audio/sfx.wav for E07. Run from video/audio.
set -e
D=22.1
ffmpeg -v error -y -ss 0.355 -t $D -i music-src.mp3 -af "afade=t=in:d=0.3,afade=t=out:st=20.3:d=1.8,volume=0.5" -ar 48000 -ac 2 music.wav
# indicator ticks follow the blinker in the 3D render (every 0.8 s), quiet
ev=( "whoosh-short 330 0.55" )
for t in 1030 1600 2400 3200 4000 4800; do ev+=( "click-soft $t 0.35" ); done
ev+=( "pop 3400 0.7" "pop 3800 0.45" "pop 4300 0.45"
      "pop 5670 0.65" "click-soft 6530 0.8" "click-soft 6780 0.8"
      "pop 10150 0.55" "click-soft 10230 0.7" "pop 10700 0.45"
      "pop 12170 0.65" "click-soft 11930 0.8" "click-soft 12180 0.8"
      "click-soft 15630 0.7" "impact-bass-1 17250 0.7" "pop 17600 0.4"
      "whoosh 18450 0.5" "pop 19550 0.55" )
inputs=(); fc=""; i=0
for e in "${ev[@]}"; do set -- $e
  inputs+=(-i "$1.mp3")
  fc+="[$i:a]aresample=48000,aformat=channel_layouts=stereo,volume=$3,adelay=$2|$2[a$i];"; i=$((i+1)); done
mix=""; for j in $(seq 0 $((i-1))); do mix+="[a$j]"; done
ffmpeg -v error -y "${inputs[@]}" -filter_complex "${fc}${mix}amix=inputs=$i:normalize=0,apad=whole_dur=$D,atrim=0:$D[out]" -map "[out]" -ar 48000 -ac 2 sfx.wav
