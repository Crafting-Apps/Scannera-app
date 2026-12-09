#!/bin/sh
# mux.sh <silent.mp4> <mix.wav> <out.mp4>: add audio, normalised to -14 LUFS for YouTube
ffmpeg -loglevel error -y -i "$1" -i "$2" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
