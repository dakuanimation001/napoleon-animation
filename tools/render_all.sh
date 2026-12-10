#!/usr/bin/env bash
# Render every scene project to napoleon/renders/scene-NN.mp4 (video only, 1080p30). Usage: render_all.sh [scene numbers...]
cd "$(dirname "$0")/../napoleon" || exit 1
LIST="${@:-01 02 03 04 05 06 07 08 09 10 11 12 13 14 15}"
for i in $LIST; do
  i=$(printf "%02d" $((10#$i)))
  s=$(date +%s)
  (cd scenes/$i && npx hyperframes render -o ../../renders/scene-$i.mp4 --fps 30 --quality delivery > ../../renders/scene-$i.log 2>&1)
  echo "scene $i rc=$? $(( $(date +%s) - s ))s $(ls -la renders/scene-$i.mp4 2>/dev/null | awk '{print $5}')"
done
echo ALLDONE
