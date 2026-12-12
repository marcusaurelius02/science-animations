# Limits from scratch (Class 11: Maharashtra HSC and NCERT Ch. 12/13)

An 8-part animated series built with [Manim Community Edition](https://www.manim.community/). Watch in order; each video is about 2-4 minutes and has on-screen captions (no voice-over).

| # | Lesson | Key idea |
|---|--------|----------|
| 1 | Getting Close Without Touching | A limit is where the outputs are heading |
| 2 | Holes in the Graph | The value at the point does not matter |
| 3 | Left, Right, and Disagreement | When a limit does not exist |
| 4 | The Limit Toolkit | Laws, factoring, rationalising |
| 5 | The Two Standard Limits | (x^n - a^n)/(x - a) and sin x / x |
| 6 | From Limits to the Derivative | Secant becomes tangent |
| 7 | From Limits to the Integral | Area from thin rectangles |
| 8 | Big Picture + Practice | Cheat-sheet and 6 problems |

Each lesson folder has a `scene.py` (the animation) and a plain-English `README.md`.

## Render

```bash
pip install manim            # needs ffmpeg, cairo, pango and a LaTeX install
./render_all.sh              # 1080p30 videos land in limits/videos/
# or a single lesson, low quality preview:
cd lesson_02_holes && manim -pql scene.py Lesson02
```

`common.py` holds the shared colours, caption helper and title/outro cards.
