#!/bin/bash
# pipeline A: the four opening stages and the short finishing stage
cd /home/claude/film_render
node film.js capture 0 398 /home/claude/film_render/seg/1_bridge.mjpeg
node film.js capture 398 1434 /home/claude/film_render/seg/2_hub.mjpeg
node film.js capture 1434 3512 /home/claude/film_render/seg/3_radii.mjpeg
node film.js capture 3512 4509 /home/claude/film_render/seg/4_aux.mjpeg
node film.js capture 6999 7337 /home/claude/film_render/seg/6_finish.mjpeg
echo "pipeline A done"
