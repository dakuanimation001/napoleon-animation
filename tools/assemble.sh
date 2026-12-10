#!/usr/bin/env bash
# Concatenate scene renders, burn English subtitles, add the mixed soundtrack -> final MP4.
# usage: assemble.sh <mix_final.wav> <out.mp4>
set -e
cd "$(dirname "$0")/.."
MIX="$1"; OUT="$2"
python3 tools/make_ass.py napoleon/script/subtitles.json napoleon/renders/subs.ass
: > napoleon/renders/concat.txt
for i in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15; do echo "file 'scene-$i.mp4'" >> napoleon/renders/concat.txt; done
ffmpeg -hide_banner -y -f concat -safe 0 -i napoleon/renders/concat.txt -c copy napoleon/renders/video_nosub.mp4
ffmpeg -hide_banner -y -i napoleon/renders/video_nosub.mp4 -i "$MIX" \
  -vf "subtitles=napoleon/renders/subs.ass:fontsdir=napoleon/vendor/fonts" \
  -c:v libx264 -preset medium -b:v 1100k -maxrate 1500k -bufsize 3000k -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
