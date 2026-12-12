#!/bin/bash
# Builds audio/music.wav and audio/sfx.wav for E06. Run from video/audio.
set -e
ffmpeg -v error -y -ss 0.355 -t 20 -i music-src.mp3 -af "afade=t=in:d=0.3,afade=t=out:st=18.2:d=1.8,volume=0.55" -ar 48000 -ac 2 music.wav
ev=( "whoosh-short 330 0.55" "pop 4490 0.7" "pop 4670 0.6" "pop 5040 0.35" "click-soft 5990 0.8" "click-soft 6990 0.8" "click-soft 7990 0.9" "riser 6050 0.45 7.0" "impact-bass-1 8980 0.7" "whoosh 15580 0.5" "pop 16640 0.55" )
inputs=(); fc=""; i=0
for e in "${ev[@]}"; do set -- $e
  if [ -n "$4" ]; then inputs+=(-ss "$4" -t 3.0 -i "$1.mp3"); else inputs+=(-i "$1.mp3"); fi
  fc+="[$i:a]aresample=48000,aformat=channel_layouts=stereo,volume=$3,adelay=$2|$2[a$i];"; i=$((i+1)); done
mix=""; for j in $(seq 0 $((i-1))); do mix+="[a$j]"; done
ffmpeg -v error -y "${inputs[@]}" -filter_complex "${fc}${mix}amix=inputs=$i:normalize=0,apad=whole_dur=20,atrim=0:20[out]" -map "[out]" -ar 48000 -ac 2 sfx.wav
