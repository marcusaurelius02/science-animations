import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson03(Lesson):
    def construct(self):
        self.title_card(3, "Left, Right, and Disagreement", "When does a limit NOT exist?")

        # ---------- Parking fare ----------
        self.say("Real life: a parking lot charges Rs 20 for every hour OR PART of an hour.")
        ax = Axes(x_range=[0, 4.6, 1], y_range=[0, 90, 20], x_length=7, y_length=4.2,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 22},
                  tips=False).shift(LEFT * 2.6 + UP * 0.3)
        xl = Text("time parked (hours)", font_size=20, color=C_DIM).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = Text("fare (Rs)", font_size=20, color=C_DIM).next_to(ax.y_axis, UP, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        fare = lambda t: 20 * math.ceil(t - 1e-9)
        segs = VGroup()
        dots = VGroup()
        for k in range(1, 5):
            segs.add(Line(ax.c2p(k - 1, 20 * k), ax.c2p(k, 20 * k), color=C_FUNC, stroke_width=5))
            dots.add(Dot(ax.c2p(k - 1, 20 * k), radius=0.08, color=BG).set_stroke(C_FUNC, 3))   # open
            dots.add(Dot(ax.c2p(k, 20 * k), radius=0.08, color=C_FUNC))                          # closed
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.4), FadeIn(dots), run_time=2.5)
        self.say("At exactly 1 hour you pay 20. One second later, you pay 40. The graph JUMPS.")

        tt = ValueTracker(0.5)
        pt = always_redraw(lambda: Dot(ax.c2p(tt.get_value(), fare(tt.get_value())),
                                       color=C_LEFT if tt.get_value() < 1 else C_RIGHT, radius=0.11))
        read = always_redraw(lambda: VGroup(
            Text(f"t = {tt.get_value():.3f} h", font_size=26),
            Text(f"fare = Rs {fare(tt.get_value())}", font_size=26,
                 color=C_LEFT if tt.get_value() < 1 else C_RIGHT)).arrange(DOWN, aligned_edge=LEFT).move_to(RIGHT * 4.6 + UP * 1.8))
        self.add(pt, read)
        self.say("Creep up on t = 1 from the LEFT (a little under 1 hour) ...", color=C_LEFT)
        for v in [0.9, 0.99, 0.999]:
            self.play(tt.animate.set_value(v), run_time=1.0)
        l_res = MathTex(r"\lim_{t\to1^-}f(t)=20", font_size=40, color=C_LEFT).move_to(RIGHT * 4.6 + UP * 0.2)
        self.play(Write(l_res))
        self.say("... then from the RIGHT (a little over 1 hour).", color=C_RIGHT)
        self.play(tt.animate.set_value(1.5), run_time=0.8)
        for v in [1.1, 1.01, 1.001]:
            self.play(tt.animate.set_value(v), run_time=1.0)
        r_res = MathTex(r"\lim_{t\to1^+}f(t)=40", font_size=40, color=C_RIGHT).move_to(RIGHT * 4.6 + DOWN * 0.7)
        self.play(Write(r_res))
        self.say("The two sides are heading to DIFFERENT heights. 20 is not 40.")
        dne = MathTex(r"\lim_{t\to1}f(t)\ \text{does not exist}", font_size=36, color=C_LIM).move_to(RIGHT * 4.3 + DOWN * 1.9)
        self.play(Write(dne))
        self.wait(1)
        self.say("Notation: x -> 1-  means 'from the left (smaller values)',  x -> 1+  means 'from the right'.")

        # ---------- rule ----------
        self.clear_all()
        rule = VGroup(
            MathTex(r"\lim_{x\to a}f(x)=L", font_size=60, color=C_LIM),
            Text("exists  exactly when", font_size=32),
            MathTex(r"\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L", font_size=52, color=WHITE),
            Text("(both sides agree on one finite number)", font_size=26, color=C_DIM)).arrange(DOWN, buff=0.45)
        self.play(FadeIn(rule, shift=UP * 0.2), run_time=1.2)
        self.wait(4)
        self.clear_all()

        # ---------- |x|/x ----------
        self.say("Another classic: f(x) = |x| / x  near x = 0.")
        ax = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1], x_length=6.5, y_length=4,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 22},
                  tips=False).shift(LEFT * 3 + UP * 0.2)
        left = ax.plot(lambda x: -1, x_range=[-3, 0], color=C_LEFT, stroke_width=5)
        right = ax.plot(lambda x: 1, x_range=[0, 3], color=C_RIGHT, stroke_width=5)
        o1 = Dot(ax.c2p(0, -1), radius=0.08, color=BG).set_stroke(C_LEFT, 3)
        o2 = Dot(ax.c2p(0, 1), radius=0.08, color=BG).set_stroke(C_RIGHT, 3)
        self.play(Create(ax))
        fx = MathTex(r"f(x)=\frac{|x|}{x}", font_size=48).move_to(RIGHT * 3.6 + UP * 2)
        self.play(Write(fx))
        self.say("For x < 0:  |x| = -x, so f(x) = -x / x = -1.   Left side is flat at -1.", color=C_LEFT)
        self.play(Create(left), FadeIn(o1))
        self.say("For x > 0:  |x| = x, so f(x) = x / x = +1.   Right side is flat at +1.", color=C_RIGHT)
        self.play(Create(right), FadeIn(o2))
        res = VGroup(MathTex(r"\lim_{x\to0^-}f(x)=-1", font_size=40, color=C_LEFT),
                     MathTex(r"\lim_{x\to0^+}f(x)=+1", font_size=40, color=C_RIGHT),
                     MathTex(r"\lim_{x\to0}f(x)\ \text{DNE}", font_size=40, color=C_LIM)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.6 + DOWN * 0.5)
        for r in res:
            self.play(Write(r))
        self.say("No single number works for both sides, so the limit does not exist (DNE).")
        self.wait(1)

        # ---------- 1/x^2 ----------
        self.clear_all()
        self.say("A third way to fail:  f(x) = 1 / x^2  as x -> 0.  Watch the heights.")
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 2], x_length=6.5, y_length=4,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 22},
                  tips=False).shift(LEFT * 3 + UP * 0.2)
        g1 = ax.plot(lambda x: 1 / x ** 2, x_range=[-3, -0.34], color=C_FUNC, stroke_width=5)
        g2 = ax.plot(lambda x: 1 / x ** 2, x_range=[0.34, 3], color=C_FUNC, stroke_width=5)
        self.play(Create(ax), Create(g1), Create(g2))
        tbl = make_table(["x", "1/x^2"], [["0.5", "4"], ["0.1", "100"], ["0.01", "10 000"], ["0.001", "1 000 000"]],
                         col_w=2.2, font=26, row_h=0.5).move_to(RIGHT * 3.6 + UP * 0.6)
        self.play(FadeIn(tbl[0]), Create(tbl[-1]))
        for i in range(1, 5):
            self.play(FadeIn(tbl[i], shift=LEFT * 0.2), run_time=0.8)
        self.say("The outputs do not settle on any number - they explode upward. No finite limit.", wait=1)
        note = Text("(Some books write the limit as  +infinity  to describe this.\nBut infinity is not a number - so the limit does not 'exist' as a real value.)",
                    font_size=22, color=C_DIM)
        note.scale_to_fit_width(6.2)
        note.move_to(RIGHT * 3.9 + DOWN * 2.1)
        self.play(FadeIn(note))
        self.wait(3)

        # ---------- summary ----------
        self.clear_all()
        head = Text("Three outcomes when x -> a", font_size=40, color=C_ACCENT).to_edge(UP, buff=0.7)
        items = VGroup(
            Text("1.  Both sides head to the SAME number   ->   limit exists", font_size=30, color=C_RIGHT),
            Text("2.  The sides head to DIFFERENT numbers (a jump)   ->   DNE", font_size=30, color=C_LEFT),
            Text("3.  The outputs blow up without bound   ->   no finite limit", font_size=30, color=C_LEFT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).next_to(head, DOWN, buff=0.9)
        self.play(FadeIn(head))
        for it in items:
            self.play(FadeIn(it, shift=RIGHT * 0.3), run_time=1.0)
            self.wait(1.2)
        self.wait(2)
        self.clear_all()
        self.outro_card("To find a limit, check BOTH sides.\nIf they disagree, the limit does not exist.",
                        "The limit toolkit - rules and algebra tricks")
