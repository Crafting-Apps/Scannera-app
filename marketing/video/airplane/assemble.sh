#!/usr/bin/env bash
# Put your two phone screen recordings under the overlay and add the sound.
# usage: ./assemble.sh clipA.mp4 A_IN A_OUT clipB.mp4 B_IN B_OUT
#   clip A (phone 1): airplane mode on -> open Scannera -> type -> QR appears. Fills 8.4-18 s (round 3).
#   clip B (phone 2): Scan QR pointed at phone 1 -> result shows.               Fills 18-23 s.
#   IN/OUT are seconds in each recording. Longer bits are sped up to fit (keep it under ~2x).
set -euo pipefail
cd "$(dirname "$0")"
A=$1; AI=$2; AO=$3; B=$4; BI=$5; BO=$6
SA=$(python3 -c "print(($AO-$AI)/9.6)"); SB=$(python3 -c "print(($BO-$BI)/5.0)")
echo "clip A speed ${SA}x, clip B speed ${SB}x"
[ -f out/overlay.mov ] || node render-alpha.js overlay.html out/overlay.mov 1080 1920 30
[ -f out/vo9.json ] || { echo "run tts9.py first (see youtube-plan.md)"; exit 1; }
[ -f out/short-9-mix.wav ] || python3 mix9.py
fit='scale=700:-2,crop=700:min(ih\,1480):0:0,fps=30,format=yuv420p'
ffmpeg -y -loglevel error -i "$A" -i "$B" -i out/overlay.mov -i out/short-9-mix.wav -filter_complex "
color=c=0x0A1022:s=1080x1920:r=30:d=30[bg];
[0:v]trim=$AI:$AO,setpts=(PTS-STARTPTS)/$SA,$fit,tpad=stop_mode=clone:stop_duration=1,setpts=PTS+8.4/TB[a];
[1:v]trim=$BI:$BO,setpts=(PTS-STARTPTS)/$SB,$fit,tpad=stop_mode=clone:stop_duration=1,setpts=PTS+18/TB[b];
[bg][a]overlay=x=190:y=400:enable='between(t,8.4,18)':eof_action=pass[v1];
[v1][b]overlay=x=190:y=400:enable='between(t,18,23)':eof_action=pass[v2];
[v2][2:v]overlay=0:0:format=auto,format=yuv420p[v]" \
 -map "[v]" -map 3:a -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -t 30 -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart out/short-9-airplane-qr.mp4
echo out/short-9-airplane-qr.mp4
