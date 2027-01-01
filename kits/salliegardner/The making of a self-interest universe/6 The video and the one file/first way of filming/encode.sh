#!/bin/bash
# one H.264 file for each stage from its captured frames, all with the same settings; the last holds its final frame for two seconds
set -e
cd /home/claude/film_render/seg
ZS='zscale=matrixin=470bg:rangein=full:matrix=709:range=limited:primariesin=709:transferin=709:primaries=709:transfer=709,format=yuv420p'
enc() {
  ffmpeg -hide_banner -loglevel error -y -f mjpeg -framerate 30 -i "$1.mjpeg" -vf "$ZS$2" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p \
    -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 "$1.part.mp4"
  mv "$1.part.mp4" "$1.mp4"
  echo "encoded $1: $(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 "$1.mp4") frames, $(( $(stat -c %s "$1.mp4") / 1024 )) KB"
}
enc 1_bridge ""; enc 2_hub ""; enc 3_radii ""; enc 4_aux ""; enc 5_sticky ""; enc 6_finish ""; enc 7_work ",tpad=stop_mode=clone:stop=60"
echo "all encoded"
