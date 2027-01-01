#!/bin/bash
# The same filmed frames and the same mix, encoded once more so that a chat lets a person download the file (under 30 MB),
# with the now box and the stitch counter given a finer encoding than the rest: their numbers change with each tie and must read right when the film is paused.
set -e
cd /home/claude/share_kit/film/run
ZS='zscale=matrixin=470bg:rangein=full:matrix=709:range=limited:primariesin=709:transferin=709:primaries=709:transfer=709,format=yuv420p'
ROI='addroi=x=1560:y=118:w=360:h=852:qoffset=-0.11,addroi=x=1700:y=1034:w=220:h=44:qoffset=-0.11'
X='ref=4:psy-rd=0.4,0:aq-strength=0.6:deblock=1,1:bframes=5'
FR="1_bridge.mjpeg 2_hub.mjpeg 3_radii.mjpeg 4_aux.mjpeg 5_sticky.mjpeg 6_finish.mjpeg 7_work.mjpeg 8_after.mjpeg"
OUT="/home/claude/share_kit/Aiming a self-interest universe - the film as a video.mp4"
PART=/home/claude/share_kit/film/smaller2.part.mp4
cat $FR | ffmpeg -hide_banner -loglevel error -y -f mjpeg -framerate 30 -i - -vf "$ZS,$ROI" -c:v libx264 -b:v 470k -preset slower -x264-params "$X" -pass 1 -passlogfile /tmp/whole2 -an -f null /dev/null
echo "first pass done $(date +%T)"
cat $FR | ffmpeg -hide_banner -loglevel error -y -f mjpeg -framerate 30 -i - -f s16le -ar 48000 -ac 2 -i mix.s16le -map 0:v -map 1:a -vf "$ZS,$ROI" -c:v libx264 -b:v 470k -preset slower -x264-params "$X" -pass 2 -passlogfile /tmp/whole2 \
  -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 128k -movflags +faststart -shortest "$PART"
mv "$PART" "$OUT"
echo "done $(date +%T): $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$OUT")"
