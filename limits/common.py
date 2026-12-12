"""Shared look-and-feel and helpers for the Limits series (Manim Community Edition)."""
from manim import *

BG = "#10151f"
C_FUNC = "#58C4DD"    # the function / curve
C_LIM = "#FFD43B"     # the limit value / the thing we care about
C_LEFT = "#FF6B6B"    # approaching from the left
C_RIGHT = "#6BCB77"   # approaching from the right
C_ACCENT = "#B197FC"  # titles / highlights
C_DIM = "#8A93A6"

config.background_color = BG


def make_table(headers, rows, col_w=1.8, font=26, row_h=0.46, header_color=C_LIM, row_colors=None):
    """Return a VGroup of row-VGroups (row 0 = headers) so a lesson can reveal it row by row."""
    out = VGroup()
    allrows = [headers] + rows
    for r, row in enumerate(allrows):
        cells = VGroup()
        for c, txt in enumerate(row):
            col = header_color if r == 0 else (row_colors[r - 1] if row_colors else WHITE)
            cells.add(Text(str(txt), font_size=font, color=col).move_to([c * col_w, -r * row_h, 0]))
        out.add(cells)
    line = Line(out[0].get_left() + LEFT * 0.3 + DOWN * row_h / 2,
                out[0].get_right() + RIGHT * 0.3 + DOWN * row_h / 2,
                color=C_DIM, stroke_width=2)
    out.add(line)
    out.move_to(ORIGIN)
    return out


class Lesson(Scene):
    """Scene with a caption bar at the bottom and title/outro cards."""

    def setup(self):
        self._cap = None

    # ---- captions ----
    def say(self, text, color=WHITE, wait=0.0, size=28):
        new = Text(text, font_size=size, color=color, line_spacing=0.9)
        if new.width > 12.4:
            new.scale_to_fit_width(12.4)
        new.to_edge(DOWN, buff=0.3)
        if self._cap is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=0.6)
        else:
            self.play(FadeOut(self._cap, shift=DOWN * 0.1), FadeIn(new, shift=UP * 0.15), run_time=0.6)
        self._cap = new
        # leave enough time to actually read the caption
        self.wait(max(wait, 0.05 * len(text)))

    def unsay(self):
        if self._cap is not None:
            self.play(FadeOut(self._cap), run_time=0.4)
            self._cap = None

    def clear_all(self):
        self.unsay()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    # ---- cards ----
    def title_card(self, no, title, subtitle):
        n = Text(f"LESSON {no}", font_size=28, color=C_ACCENT, weight=BOLD)
        t = Text(title, font_size=54, weight=BOLD)
        if t.width > 12:
            t.scale_to_fit_width(12)
        s = Text(subtitle, font_size=28, color=C_DIM)
        g = VGroup(n, t, s).arrange(DOWN, buff=0.35)
        self.play(FadeIn(g, shift=UP * 0.3), run_time=1)
        self.wait(1.8)
        self.play(FadeOut(g), run_time=0.6)

    def outro_card(self, takeaway, nxt=None):
        a = Text("Remember", font_size=26, color=C_ACCENT, weight=BOLD)
        b = Text(takeaway, font_size=34, line_spacing=1.0)
        if b.width > 12:
            b.scale_to_fit_width(12)
        g = VGroup(a, b).arrange(DOWN, buff=0.4)
        if nxt:
            g.add(Text("Next: " + nxt, font_size=26, color=C_DIM))
            g.arrange(DOWN, buff=0.45)
        self.play(FadeIn(g, shift=UP * 0.2), run_time=1)
        self.wait(4)
        self.play(FadeOut(g), run_time=0.8)
