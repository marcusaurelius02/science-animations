import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson05(Lesson):
    def construct(self):
        self.title_card(5, "The Two Standard Limits", "Results you will use again and again (NCERT Ch. 12)")

        # =============== Part A: (x^n - a^n)/(x - a) ===============
        self.say("Standard limit #1:  what does (x^n - a^n) / (x - a)  head to as x -> a?")
        e = MathTex(r"\lim_{x\to a}\frac{x^n-a^n}{x-a}", font_size=64).move_to(UP * 2.3)
        self.play(Write(e))
        self.say("Start with a concrete case: n = 3, a = 2.   (x^3 - 8)/(x - 2)")
        f = lambda x: (x ** 3 - 8) / (x - 2)
        rows = [[f"{x:g}", f"{f(x):.4f}"] for x in [1.9, 1.99, 1.999, 2.001, 2.01, 2.1]]
        cols = [C_LEFT] * 3 + [C_RIGHT] * 3
        tbl = make_table(["x", "(x^3 - 8)/(x - 2)"], rows, col_w=3.4, font=26, row_h=0.46, row_colors=cols).move_to(DOWN * 0.5)
        self.play(FadeIn(tbl[0]), Create(tbl[-1]))
        for i in range(1, 7):
            self.play(FadeIn(tbl[i], shift=UP * 0.15), run_time=0.6)
        self.say("Both sides head to 12. But WHY 12?   Is 12 related to n = 3 and a = 2?")
        self.wait(1)
        self.play(FadeOut(tbl))

        why = MathTex(r"x^3-8=(x-2)(x^2+2x+4)", font_size=48).move_to(UP * 0.5)
        self.play(Write(why))
        sub = MathTex(r"\frac{x^3-8}{x-2}=x^2+2x+4\ \xrightarrow{x\to2}\ 4+4+4=12", font_size=46, color=C_LIM).next_to(why, DOWN, buff=0.6)
        self.play(Write(sub))
        self.say("Three terms, each turns into 2^2 = 4.   3 terms x 4 = 12 = 3 x 2^2.")
        self.wait(2)
        self.play(FadeOut(why), FadeOut(sub), FadeOut(e))

        # general pattern with n = 5 boxes
        self.say("In general:  x^n - a^n  =  (x - a) times a sum of n terms.  Here n = 5.")
        terms = [r"x^4", r"x^3a", r"x^2a^2", r"xa^3", r"a^4"]
        boxes = VGroup(*[VGroup(RoundedRectangle(width=1.7, height=0.95, corner_radius=0.15, color=C_FUNC),
                                MathTex(t, font_size=40)) for t in terms]).arrange(RIGHT, buff=0.25).move_to(UP * 1.2)
        head = MathTex(r"\frac{x^5-a^5}{x-a}=", font_size=44).next_to(boxes, UP, buff=0.5).align_to(boxes, LEFT)
        self.play(Write(head), LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in boxes], lag_ratio=0.2))
        self.say("Now let x -> a.  Every term becomes  a^4.")
        news = VGroup(*[VGroup(RoundedRectangle(width=1.7, height=0.95, corner_radius=0.15, color=C_LIM),
                               MathTex(r"a^4", font_size=40, color=C_LIM)).move_to(b) for b in boxes])
        self.play(*[Transform(b, n) for b, n in zip(boxes, news)], run_time=1.5)
        br = Brace(boxes, DOWN, color=C_LIM)
        brt = Text("5 terms,  each a^4", font_size=28, color=C_LIM).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), Write(brt))
        res = MathTex(r"=5a^4", font_size=56, color=C_LIM).next_to(brt, DOWN, buff=0.4)
        self.play(Write(res))
        self.wait(1)
        self.play(FadeOut(VGroup(head, boxes, br, brt, res)))

        box = VGroup(
            MathTex(r"\lim_{x\to a}\frac{x^n-a^n}{x-a}=n\,a^{\,n-1}", font_size=64, color=C_LIM),
            Text("n terms, each becoming a^(n-1)", font_size=26, color=C_DIM)).arrange(DOWN, buff=0.4).move_to(UP * 0.8)
        self.play(Write(box[0]), FadeIn(box[1]))
        self.say("Try it:  n = 5, a = 1  gives 5.     n = 4, a = 3  gives 4 x 27 = 108.", wait=2)
        self.say("(Spoiler: this is exactly how we differentiate x^n later!)", color=C_ACCENT, wait=2)
        self.clear_all()

        # =============== Part B: sin x / x ===============
        self.say("Standard limit #2:  sin(x) / x  as x -> 0.     Plug in 0 and you get 0/0 again!")
        R = 1.8
        C = np.array([-3.9, 0.7, 0])
        th = ValueTracker(1.2)
        circle = Circle(radius=R, color=GREY_B, stroke_width=2).move_to(C)
        xaxis = Line(C + LEFT * 2.3, C + RIGHT * 2.6, color=GREY_B, stroke_width=2)
        P = lambda: C + R * np.array([math.cos(th.get_value()), math.sin(th.get_value()), 0])
        F = lambda: C + R * np.array([math.cos(th.get_value()), 0, 0])
        radius = always_redraw(lambda: Line(C, P(), color=WHITE, stroke_width=3))
        arc = always_redraw(lambda: Arc(radius=R, start_angle=0, angle=max(th.get_value(), 1e-3), arc_center=C,
                                        color=C_LIM, stroke_width=7))
        sinseg = always_redraw(lambda: Line(F(), P(), color=C_FUNC, stroke_width=7))
        pd = always_redraw(lambda: Dot(P(), radius=0.07, color=WHITE))
        self.play(Create(circle), Create(xaxis), Create(radius), Create(arc), Create(sinseg), FadeIn(pd))
        l_arc = Text("arc length = x", font_size=22, color=C_LIM).move_to(C + DOWN * 2.35)
        l_sin = Text("sin x (height)", font_size=22, color=C_FUNC).next_to(l_arc, DOWN, buff=0.15)
        self.play(FadeIn(l_arc), FadeIn(l_sin))
        self.say("On a circle of radius 1:  the ARC length is x (in radians), the HEIGHT is sin x.")

        ax = Axes(x_range=[0, 3.2, 1], y_range=[0, 1.2, 0.5], x_length=5.0, y_length=3.2,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 20},
                  tips=False).move_to(RIGHT * 3.6 + UP * 0.9)
        g = ax.plot(lambda x: math.sin(x) / x, x_range=[0.001, 3.2], color=C_FUNC, stroke_width=4)
        hole = Dot(ax.c2p(0, 1), radius=0.08, color=BG).set_stroke(C_FUNC, 3)
        title = MathTex(r"y=\frac{\sin x}{x}", font_size=34).next_to(ax, UP, buff=0.15)
        self.play(Create(ax), Create(g), FadeIn(hole), Write(title))
        mark = always_redraw(lambda: Dot(ax.c2p(th.get_value(), math.sin(th.get_value()) / th.get_value()),
                                         color=C_LIM, radius=0.09))
        ratio = always_redraw(lambda: VGroup(
            MathTex(r"\frac{\sin x}{x}=", font_size=36),
            DecimalNumber(math.sin(th.get_value()) / th.get_value(), num_decimal_places=5, font_size=36, color=C_LIM)
        ).arrange(RIGHT, buff=0.15).move_to(RIGHT * 3.6 + DOWN * 1.6))
        xr = always_redraw(lambda: VGroup(
            MathTex(r"x=", font_size=30),
            DecimalNumber(th.get_value(), num_decimal_places=4, font_size=30)).arrange(RIGHT, buff=0.1).move_to(RIGHT * 3.6 + DOWN * 2.35))
        self.add(mark, ratio, xr)
        self.say("Now shrink the angle. Watch the arc and the height squeeze together...")
        self.play(th.animate.set_value(0.6), run_time=3)
        self.play(th.animate.set_value(0.25), run_time=3)
        self.say("When the angle is tiny, arc and height are almost the same length. So their ratio -> 1.", color=C_LIM)
        self.play(th.animate.set_value(0.03), run_time=4)
        self.wait(1)
        res = MathTex(r"\lim_{x\to0}\frac{\sin x}{x}=1", font_size=56, color=C_LIM).move_to(DOWN * 0.0 + LEFT * 0.0)
        self.clear_all()
        res.move_to(UP * 2.7)
        self.play(Write(res))
        warn = VGroup(Text("Warning: x must be in RADIANS!", font_size=30, color=C_LEFT),
                      Text("In degrees the limit would be pi/180 = 0.01745, not 1.", font_size=26, color=C_DIM)).arrange(DOWN, buff=0.25).next_to(res, DOWN, buff=0.6)
        self.play(FadeIn(warn))
        self.wait(3)
        self.play(FadeOut(warn))

        # example
        self.say("How to use it:  lim sin(3x)/x  as x -> 0.   Trick: make the bottom match the inside of sin.")
        ex = VGroup(
            MathTex(r"\lim_{x\to0}\frac{\sin 3x}{x}=\lim_{x\to0}3\cdot\frac{\sin 3x}{3x}", font_size=46),
            MathTex(r"=3\cdot\underbrace{\lim_{u\to0}\frac{\sin u}{u}}_{=1}\quad(u=3x\to0)", font_size=46),
            MathTex(r"=3", font_size=56, color=C_LIM)).arrange(DOWN, buff=0.3).next_to(res, DOWN, buff=0.4)
        for part in ex:
            self.play(Write(part))
            self.wait(1)
        self.wait(2)
        self.clear_all()
        self.outro_card("(x^n - a^n)/(x - a)  ->  n a^(n-1)        sin x / x  ->  1  (radians)",
                        "From limits to the derivative - secant to tangent")
