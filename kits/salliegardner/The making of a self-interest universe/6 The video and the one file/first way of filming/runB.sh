#!/bin/bash
# pipeline B: the sticky spiral and the web at work
cd /home/claude/film_render
node film.js capture 4509 6999 /home/claude/film_render/seg/5_sticky.mjpeg
node film.js capture 7337 9560 /home/claude/film_render/seg/7_work.mjpeg
echo "pipeline B done"
