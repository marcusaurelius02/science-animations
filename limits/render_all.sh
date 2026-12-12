#!/bin/bash
# Render every lesson to 1080p30 into ./videos/  (usage: ./render_all.sh [quality-flags])
set -e
cd "$(dirname "$0")"
mkdir -p videos
for d in lesson_*/; do
  d=${d%/}
  cls=$(grep -oP '^class \K\w+(?=\(Lesson\))' $d/scene.py | head -1)
  ( cd $d && manim -r 1920,1080 --fps 30 --media_dir ../.render/$d scene.py $cls >/dev/null 2>&1 \
    && cp ../.render/$d/videos/scene/1080p30/$cls.mp4 ../videos/$d.mp4 && echo "done $d" ) &
  while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 2; done
done
wait
