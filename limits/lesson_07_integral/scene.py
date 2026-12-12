import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


def lower_sum(n):   # left-endpoint rectangles of x^2 on [0,1]
    return (n - 1) * (2 * n - 1) / (6 * n * n)


def upper_sum(n):   # right-endpoint rectangles
    return (n + 1) * (2 * n + 1) / (6 * n * n)


class Lesson07(Lesson):
    def construct(self):
        self.title_card(7, "From Limits to the Integral", "Area of a curvy shape = limit of rectangle areas")

        hook = VGroup(
            Text("A farmer has a field with one curved side.", font_size=34),
            Text("Rectangles are easy: area = length x breadth.", font_size=32, color=C_FUNC),
            Text("Curves are hard.  Idea: cover the field with thin rectangles!", font_size=32, color=C_LIM)).arrange(DOWN, buff=0.5)
        for h in hook:
            self.play(FadeIn(h, shift=UP * 0.2), run_time=1)
            self.wait(1.6)
        self.play(FadeOut(hook))

        ax = Axes(x_range=[0, 1.2, 0.25], y_range=[0, 1.2, 0.25], x_length=5.6, y_length=4.4,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 18, "decimal_number_config": {"num_decimal_places": 2}},
                  tips=False).move_to(LEFT * 3.6 + UP * 0.2)
        g = ax.plot(lambda x: x ** 2, x_range=[0, 1.1], color=C_FUNC, stroke_width=5)
        gl = MathTex(r"y=x^2", font_size=36, color=C_FUNC).next_to(ax.c2p(1.0, 1.0), LEFT, buff=0.3).shift(UP * 0.3)
        area = ax.get_area(g, x_range=[0, 1], color=C_FUNC, opacity=0.25)
        self.play(Create(ax), Create(g), Write(gl))
        self.play(FadeIn(area))
        q = Text("Area under y = x^2  from x = 0 to x = 1 ?", font_size=30, color=C_LIM)
        q.scale_to_fit_width(6.6)
        q.move_to(RIGHT * 3.4 + UP * 2.9)
        self.play(Write(q))
        self.say("We want the area of this curvy region. No formula for 'curvy' - but we can use rectangles.")
        self.play(FadeOut(area))

        # rectangles
        n = 4
        low = ax.get_riemann_rectangles(g, x_range=[0, 1], dx=1 / n, input_sample_type="left", color=(C_FUNC, C_FUNC),
                                        fill_opacity=0.6, stroke_width=1, stroke_color=WHITE)
        up = ax.get_riemann_rectangles(g, x_range=[0, 1], dx=1 / n, input_sample_type="right", color=(C_LEFT, C_LEFT),
                                       fill_opacity=0.3, stroke_width=1, stroke_color=WHITE)
        self.play(Create(up), run_time=1.5)
        self.say("RED rectangles stick out above the curve: they OVER-estimate the area.", color=C_LEFT)
        self.play(Create(low), run_time=1.5)
        self.say("BLUE rectangles stay under the curve: they UNDER-estimate it. The truth is squeezed in between!", color=C_FUNC)

        def panel(n_):
            return VGroup(
                Text(f"rectangles:  n = {n_}", font_size=28),
                Text(f"under-estimate = {lower_sum(n_):.5f}", font_size=28, color=C_FUNC),
                Text(f"over-estimate   = {upper_sum(n_):.5f}", font_size=28, color=C_LEFT),
                Text(f"gap = {upper_sum(n_) - lower_sum(n_):.5f}", font_size=24, color=C_DIM)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 3.5 + UP * 1.0)
        pnl = panel(n)
        self.play(FadeIn(pnl))
        self.say("Only 4 rectangles: the answer is somewhere between 0.21875 and 0.46875. Not very precise.")
        for n in [8, 16, 32, 64]:
            lo = ax.get_riemann_rectangles(g, x_range=[0, 1], dx=1 / n, input_sample_type="left", color=(C_FUNC, C_FUNC),
                                           fill_opacity=0.6, stroke_width=0.5, stroke_color=WHITE)
            hi = ax.get_riemann_rectangles(g, x_range=[0, 1], dx=1 / n, input_sample_type="right", color=(C_LEFT, C_LEFT),
                                           fill_opacity=0.3, stroke_width=0.5, stroke_color=WHITE)
            newp = panel(n)
            self.play(Transform(low, lo), Transform(up, hi), Transform(pnl, newp), run_time=1.6)
            if n == 8:
                self.say("Double the rectangles: the over- and under-estimates move closer together.")
            if n == 64:
                self.say("Thinner slices, tighter squeeze.  Both estimates are creeping towards 0.3333...", color=C_LIM)
            self.wait(1.2)
        self.wait(1)

        # ---------- the limit ----------
        self.clear_all()
        self.say("Let's make it exact.  n rectangles, each of width 1/n.  The k-th (right-hand) one has height (k/n)^2.")
        s = VGroup(
            MathTex(r"S_n=\sum_{k=1}^{n}\left(\frac kn\right)^2\cdot\frac1n=\frac{1}{n^3}\,(1^2+2^2+\dots+n^2)", font_size=40),
            MathTex(r"=\frac{1}{n^3}\cdot\frac{n(n+1)(2n+1)}{6}=\frac{(n+1)(2n+1)}{6n^2}", font_size=40),
            MathTex(r"=\frac16\left(1+\frac1n\right)\left(2+\frac1n\right)", font_size=44)).arrange(DOWN, buff=0.45).move_to(UP * 1.3)
        for line in s:
            self.play(Write(line))
            self.wait(1.2)
        self.say("Now let n -> infinity (the rectangles get infinitely thin). 1/n -> 0. Our limit rules from Lesson 4 apply!")
        lim = MathTex(r"\lim_{n\to\infty}S_n=\frac16(1+0)(2+0)=\frac13", font_size=52, color=C_LIM).next_to(s, DOWN, buff=0.7)
        self.play(Write(lim))
        self.wait(2)
        self.say("The under-estimates have the same limit, so the squeeze is complete: Area = 1/3 exactly.", wait=1)
        self.clear_all()

        # ---------- notation + connection ----------
        self.say("This 'limit of a sum of thin rectangles' has its own name and symbol: the INTEGRAL.")
        integ = MathTex(r"\int_0^1 x^2\,dx=\lim_{n\to\infty}\sum_{k=1}^{n} f(x_k)\,\Delta x=\frac13", font_size=54, color=C_LIM).move_to(UP * 1.5)
        self.play(Write(integ))
        notes = VGroup(
            Text("the stretched S stands for  'Sum'", font_size=26),
            Text("dx = an infinitely thin width,  f(x) = the height", font_size=26),
            Text("Area under a speed-time graph = distance travelled", font_size=26, color=C_FUNC)).arrange(DOWN, buff=0.35).next_to(integ, DOWN, buff=0.8)
        for t in notes:
            self.play(FadeIn(t, shift=UP * 0.15))
            self.wait(1.6)
        self.wait(1)
        self.say("Derivative: zoom in on ONE point (limit of rise/run).   Integral: add up INFINITELY many slices (limit of a sum).", color=C_LIM, wait=1)
        self.clear_all()
        self.outro_card("Integral = limit of a sum of thin rectangles.\nDerivative = limit of rise / run.  Both are built on limits!",
                        "Recap, big picture and practice problems")
