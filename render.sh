#!/bin/bash
# usage: ./render.sh NN   -> renders dayNN/film.py + dayNN/audio.py to videos/dayNN.mp4 and checks it
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); export PYTHONPATH="$R/lib"; cd "$R/day$1"
N=$(python3 -c "import film;print(int(film.OUT*30))"); H=$((N/2))
python3 audio.py
python3 film.py 0 $H p1.mp4 & A=$!; python3 film.py $H $N p2.mp4 & B=$!; wait $A; wait $B
printf 'file p1.mp4\nfile p2.mp4\n' > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$R/videos/day$1.mp4"
rm -f p1.mp4 p2.mp4 l.txt a.wav; python3 "$R/check.py" "$R/videos/day$1.mp4"
