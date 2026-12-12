import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson06(Lesson):
    def construct(self):
        self.title_card(6, "From Limits to the Derivative", "Secant lines become tangent lines")

        # ---------- hook ----------
        hook = VGroup(
            Text("Your car's speedometer says 60 km/h  RIGHT NOW.", font_size=34),
            Text("But speed = distance / time, and an instant has NO time gap.", font_size=30, color=C_LEFT),
            Text("So how can an instant have a speed?", font_size=34, color=C_LIM)).arrange(DOWN, buff=0.5)
        for h in hook:
            self.play(FadeIn(h, shift=UP * 0.2), run_time=1.0)
            self.wait(1.8)
        self.say("Answer: a LIMIT.  Measure the average speed over a shorter and shorter gap.")
        self.play(FadeOut(hook))
        self.unsay()

        # ---------- graph ----------
        ax = Axes(x_range=[0, 3.6, 1], y_range=[-2, 11, 2], x_length=6.0, y_length=4.6,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 20},
                  tips=False).move_to(LEFT * 3.4 + UP * 0.1)
        f = lambda x: x ** 2
        curve = ax.plot(f, x_range=[0, 3.15], color=C_FUNC, stroke_width=5)
        xl = Text("time t (s)", font_size=20, color=C_DIM).next_to(ax.x_axis, DOWN, buff=0.4).align_to(ax.x_axis, RIGHT)
        yl = Text("distance f(t) = t^2  (m)", font_size=20, color=C_DIM).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT).shift(LEFT * 0.2)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(curve))
        self.say("A car's distance travelled is f(t) = t^2.   How fast is it going at exactly t = 1 s?")
        a = 1.0
        P = Dot(ax.c2p(a, f(a)), color=C_LIM, radius=0.1)
        self.play(FadeIn(P))

        h = ValueTracker(2.0)
        Q = always_redraw(lambda: Dot(ax.c2p(a + h.get_value(), f(a + h.get_value())), color=C_LEFT, radius=0.1))
        slope = lambda: (f(a + h.get_value()) - f(a)) / h.get_value()

        def secant():
            m = slope()
            x1, x2 = 0.4, a + h.get_value() + 0.25
            return Line(ax.c2p(x1, f(a) + m * (x1 - a)), ax.c2p(x2, f(a) + m * (x2 - a)), color=C_LEFT, stroke_width=4)
        sec = always_redraw(secant)
        run = always_redraw(lambda: DashedLine(ax.c2p(a, f(a)), ax.c2p(a + h.get_value(), f(a)), color=C_DIM, stroke_width=3))
        rise = always_redraw(lambda: DashedLine(ax.c2p(a + h.get_value(), f(a)), ax.c2p(a + h.get_value(), f(a + h.get_value())),
                                                color=C_DIM, stroke_width=3))
        hl = always_redraw(lambda: Text("h", font_size=22, color=C_DIM).next_to(run, DOWN, buff=0.08))
        self.add(sec, run, rise, hl, Q)
        self.say("Pick a second moment Q, h seconds later. Average speed over that gap = slope of the red SECANT line.", wait=1)

        ro = always_redraw(lambda: VGroup(
            MathTex(r"h=", font_size=34), DecimalNumber(h.get_value(), num_decimal_places=3, font_size=34),
            MathTex(r"\quad\text{slope}=", font_size=34), DecimalNumber(slope(), num_decimal_places=3, font_size=34, color=C_LEFT)
        ).arrange(RIGHT, buff=0.12).move_to(RIGHT * 3.3 + UP * 3.0))
        self.add(ro)
        tbl = make_table(["gap h (s)", "average speed (m/s)"], [], col_w=3.0, font=24).move_to(RIGHT * 3.3 + UP * 1.5)
        data = [(2.0, None), (1.0, 3.0), (0.5, 2.5), (0.1, 2.1), (0.01, 2.01), (0.001, 2.001)]
        rows = VGroup()
        self.play(FadeIn(tbl[0]), Create(tbl[-1]))
        ys = 0
        for k, (hv, _) in enumerate(data):
            self.play(h.animate.set_value(hv), run_time=2.0 if k else 0.5)
            if k:
                sv = (f(a + hv) - f(a)) / hv
                r = VGroup(Text(f"{hv:g}", font_size=24), Text(f"{sv:g}", font_size=24, color=C_LEFT))
                r[0].move_to(tbl[0][0].get_center() + DOWN * 0.46 * k)
                r[1].move_to(tbl[0][1].get_center() + DOWN * 0.46 * k)
                rows.add(r)
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.5)
            if k == 3:
                self.say("As the gap h shrinks, Q slides down towards P, and the secant ROTATES...")
        self.say("...into the TANGENT line - the line that just touches the curve at P.  Slope -> 2.", color=C_LIM)
        self.wait(1)

        # ---------- algebra ----------
        self.play(FadeOut(tbl), FadeOut(rows), FadeOut(ro))
        self.say("The slope of the secant is a fraction.  Its limit as h -> 0 is the derivative.")
        alg = VGroup(
            MathTex(r"\text{slope}=\frac{f(1+h)-f(1)}{h}=\frac{(1+h)^2-1}{h}", font_size=34),
            MathTex(r"=\frac{2h+h^2}{h}=2+h", font_size=34),
            MathTex(r"\lim_{h\to0}(2+h)=2", font_size=40, color=C_LIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + UP * 1.0)
        for line in alg:
            self.play(Write(line))
            self.wait(1)
        self.say("The car is doing exactly 2 m/s at t = 1 s. A limit gave us the speed of an instant!", color=C_LIM, wait=1)
        self.play(FadeOut(alg))
        defn = MathTex(r"f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}", font_size=44, color=C_LIM).move_to(RIGHT * 3.4 + UP * 2.9)
        lab = Text("the DERIVATIVE of f at a", font_size=24, color=C_DIM).next_to(defn, DOWN, buff=0.2)
        self.play(Write(defn), FadeIn(lab))
        self.say("This is the definition of the derivative = slope of the tangent = instantaneous rate of change.", wait=2)

        # ---------- derivative function ----------
        self.play(*[FadeOut(m) for m in (sec, run, rise, hl, Q, P)])
        at = ValueTracker(0.3)
        def tang():
            a_ = at.get_value()
            dx = min(0.7, 1.2 / (2 * a_ + 0.001))
            return Line(ax.c2p(a_ - dx, f(a_) - 2 * a_ * dx), ax.c2p(a_ + dx, f(a_) + 2 * a_ * dx), color=C_LIM, stroke_width=4)
        tangent = always_redraw(tang)
        pt = always_redraw(lambda: Dot(ax.c2p(at.get_value(), f(at.get_value())), color=C_LIM, radius=0.1))
        ax2 = Axes(x_range=[0, 3.6, 1], y_range=[0, 7, 2], x_length=4.4, y_length=2.5,
                   axis_config={"color": GREY_B, "include_numbers": True, "font_size": 18},
                   tips=False).move_to(RIGHT * 3.7 + DOWN * 0.6)
        l2 = Text("slope of tangent", font_size=20, color=C_DIM).next_to(ax2.y_axis, UP, buff=0.1).shift(RIGHT * 0.9)
        self.add(tangent, pt)
        self.play(Create(ax2), FadeIn(l2))
        trace = always_redraw(lambda: ax2.plot(lambda x: 2 * x, x_range=[0, max(at.get_value(), 0.02)], color=C_LIM, stroke_width=4))
        dot2 = always_redraw(lambda: Dot(ax2.c2p(at.get_value(), 2 * at.get_value()), color=C_LIM, radius=0.08))
        self.add(trace, dot2)
        self.say("Slide the touching point along the curve and record the tangent's slope on the second graph.")
        self.play(at.animate.set_value(3.0), run_time=7, rate_func=linear)
        self.say("The slopes make a perfect straight line: slope = 2t.   f(t) = t^2   ->   f'(t) = 2t.", color=C_LIM, wait=1)
        fin = MathTex(r"f(x)=x^2\ \Longrightarrow\ f'(x)=2x", font_size=42, color=C_LIM).move_to(RIGHT * 3.4 + UP * 2.8)
        self.play(FadeOut(defn), FadeOut(lab))
        self.play(Write(fin))
        self.wait(3)
        self.clear_all()
        self.outro_card("Derivative = limit of (rise / run) as the run shrinks to zero.\nSecant -> tangent.  Average speed -> speed at an instant.",
                        "From limits to the integral - area from rectangles")
