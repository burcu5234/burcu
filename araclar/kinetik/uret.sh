#!/bin/bash
# uret.sh BOLUM.html SES.mp3 OLAYLAR.json CIKTI.mp4 SURE [NEFES_SN NEFES_SURE]
# Kareler + seslendirme + geçiş sesleri. NEFES: seslendirmenin o saniyesine eklenen sessizlik.
set -e; K=$(cd "$(dirname "$0")" && pwd); G=$(mktemp -d); trap 'rm -rf "$G"' EXIT
N=${6:-0.01}; B=${7:-0}
python3 "$K/ses.py" "$G/e.wav" "$3" "$5" & P=$!; node "$K/render.js" "$1" "$G/k"; wait $P
# SES yerine "-": seslendirmesiz taslak, yalnızca geçiş sesleri
if [ "$2" = "-" ]; then ffmpeg -y -loglevel error -framerate 30 -i "$G/k/%05d.jpg" -i "$G/e.wav" -map 0:v -map 1:a -t "$5" -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$4"; exit; fi
ffmpeg -y -loglevel error -framerate 30 -i "$G/k/%05d.jpg" -i "$2" -i "$G/e.wav" -filter_complex "[1]aresample=48000,asplit[a][b];[a]atrim=0:$N[a1];[b]atrim=$N,asetpts=PTS-STARTPTS,adelay=$(python3 -c "print(int($B*1000))"):all=1[b1];[a1][b1]concat=n=2:v=0:a=1,adelay=100:all=1,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo,apad[s];[2]volume=0.5[f];[s][f]amix=inputs=2:normalize=0,alimiter=limit=0.89[m]" -map 0:v -map "[m]" -t "$5" -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$4"
