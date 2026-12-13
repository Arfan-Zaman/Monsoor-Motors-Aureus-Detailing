#!/bin/bash
# Builds audio/music.wav and audio/sfx.wav for E08. Run from video/audio.
set -e
D=22.6
ffmpeg -v error -y -ss 0.355 -t $D -i music-src.mp3 -af "afade=t=in:d=0.3,afade=t=out:st=20.8:d=1.8,volume=0.5" -ar 48000 -ac 2 music.wav
ev=( "whoosh-short 330 0.55" )
# indicator ticks (blinker period 0.8 s): quiet while waiting, quieter while driving
for t in 700 1500 2300 3100 3900 4700; do ev+=( "click-soft $t 0.3" ); done
for t in 10300 11100 11900 12700 13500 14300 15100 15900 16700 17500; do ev+=( "click-soft $t 0.22" ); done
ev+=( "pop 4300 0.7" "pop 4480 0.6" "pop 5040 0.35"
      "click-soft 6000 0.8" "click-soft 7000 0.8" "click-soft 8000 0.9" "riser 6050 0.45 7.0"
      "impact-bass-1 8980 0.7" "pop 9420 0.5" "pop 9920 0.45" "pop 12620 0.45" "pop 15820 0.5"
      "whoosh 18750 0.5" "pop 19900 0.55" )
inputs=(); fc=""; i=0
for e in "${ev[@]}"; do set -- $e
  if [ -n "$4" ]; then inputs+=(-ss "$4" -t 3.0 -i "$1.mp3"); else inputs+=(-i "$1.mp3"); fi
  fc+="[$i:a]aresample=48000,aformat=channel_layouts=stereo,volume=$3,adelay=$2|$2[a$i];"; i=$((i+1)); done
mix=""; for j in $(seq 0 $((i-1))); do mix+="[a$j]"; done
ffmpeg -v error -y "${inputs[@]}" -filter_complex "${fc}${mix}amix=inputs=$i:normalize=0,apad=whole_dur=$D,atrim=0:$D[out]" -map "[out]" -ar 48000 -ac 2 sfx.wav
