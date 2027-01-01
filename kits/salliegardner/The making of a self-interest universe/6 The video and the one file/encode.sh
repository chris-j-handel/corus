#!/bin/bash
# each stage's frames to its own file, the files joined with no second encoding, and the mix added.   encode.sh <run dir> <out.mp4>
set -e
D="$1"; OUT="$2"; cd "$D"
ZS='zscale=matrixin=470bg:rangein=full:matrix=709:range=limited:primariesin=709:transferin=709:primaries=709:transfer=709,format=yuv420p'
: > list.txt
for f in $(ls *.mjpeg | sort); do s="${f%.mjpeg}"
  ffmpeg -hide_banner -loglevel error -y -f mjpeg -framerate 30 -i "$f" -vf "$ZS" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p \
    -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 "$s.part.mp4"
  mv "$s.part.mp4" "$s.mp4"; echo "file '$s.mp4'" >> list.txt
  echo "encoded $s: $(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 "$s.mp4") frames, $(( $(stat -c %s "$s.mp4") / 1024 )) KB"
done
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i list.txt -c copy picture.part.mp4 && mv picture.part.mp4 picture.mp4
ffmpeg -hide_banner -loglevel error -y -i picture.mp4 -f s16le -ar 48000 -ac 2 -i mix.s16le -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT.part.mp4" && mv "$OUT.part.mp4" "$OUT"
echo "joined: $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$OUT")"
