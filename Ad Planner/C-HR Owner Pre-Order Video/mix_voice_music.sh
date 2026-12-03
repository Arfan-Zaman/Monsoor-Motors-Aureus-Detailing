#!/bin/zsh
# Owner C-HR reel: clean the voice and premix it with the music (music ducks under the voice).
# Run from this folder:  zsh mix_voice_music.sh
# In:  ~/Downloads/03_12_2026.mp4 (raw), reel/assets/audio/music-groove.mp3
# Out: work/raw-voice.wav, work/voice-v4.wav, reel/assets/audio/mix-vm.wav (used by reel/index.html)
set -e
SRC=~/Downloads/03_12_2026.mp4
mkdir -p work
# 1. same cuts as the picture: keep 0-0.95, cut the dead pan 0.95-1.70, cut "new" 7.80-8.10
ffmpeg -v error -y -i "$SRC" -filter_complex "[0:a]atrim=0:0.95,asetpts=N/SR/TB[a];[0:a]atrim=1.70:7.80,asetpts=N/SR/TB[b];[0:a]atrim=8.10:23.617,asetpts=N/SR/TB[c];[a][b][c]concat=n=3:v=0:a=1,aformat=sample_rates=48000:channel_layouts=mono" work/raw-voice.wav
# 2. noise reduction (FFT + non-local means), gentle gate between words, de-mud, presence, de-ess, light compression
CH="highpass=f=85,lowpass=f=12500,afftdn=nr=24:nf=-42:tn=1,anlmdn=s=0.0004:p=0.002:r=0.006,agate=threshold=0.03:ratio=4:range=0.12:attack=3:release=250:knee=3,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.4:g=3,deesser=i=0.35,acompressor=threshold=-24dB:ratio=2.5:attack=5:release=90:makeup=2"
ffmpeg -v error -y -i work/raw-voice.wav -af "$CH" -ar 48000 work/v4a.wav
I=$(ffmpeg -i work/v4a.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-14-($I))")
ffmpeg -v error -y -i work/v4a.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 work/voice-v4.wav
# 3. music: carve 2.5 kHz for the voice, about 17 dB under the voice after ducking (-31.6 vs -14 LUFS) while he talks, lifts on the end card
ffmpeg -v error -y -i work/voice-v4.wav -i reel/assets/audio/music-groove.mp3 -filter_complex "\
[1:a]atrim=0:25.5,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,equalizer=f=2500:t=q:w=1.5:g=-5,volume='if(lt(t,22.45),0.18,0.5)':eval=frame,afade=t=in:d=0.3,afade=t=out:st=24.4:d=1.1[m];\
[0:a]apad=whole_dur=25.5,aformat=channel_layouts=stereo,asplit[v][sc];\
[m][sc]sidechaincompress=threshold=0.15:ratio=2.5:attack=15:release=400[md];\
[v][md]amix=inputs=2:normalize=0:duration=first[out]" -map "[out]" -ar 48000 reel/assets/audio/mix-vm.wav
echo "voice-v4 and mix-vm written"
