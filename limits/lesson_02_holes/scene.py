import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson02(Lesson):
    def construct(self):
        self.title_card(2, "Holes in the Graph", "A limit can exist even where the function does not")

        f = lambda x: (x ** 2 - 4) / (x - 2)
        formula = MathTex(r"f(x)=\frac{x^2-4}{x-2}", font_size=54).move_to(UP * 0.8)
        self.play(Write(formula))
        self.say("Question: what is f(2)?  Let's just put x = 2 and see.")
        plug = MathTex(r"f(2)=\frac{2^2-4}{2-2}=\frac{0}{0}", font_size=54).next_to(formula, DOWN, buff=0.6)
        self.play(Write(plug))
        cross = Cross(plug[0][-3:], color=C_LEFT)
        self.say("0/0 has no meaning. The function is NOT defined at x = 2. A hole!", color=C_LEFT)
        self.play(plug.animate.set_color(C_LEFT))
        self.wait(1)
        self.say("But we can still ask: what value is f(x) trying to reach as x sneaks up on 2?")
        self.clear_all()

        # ---------- graph ----------
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 7, 1], x_length=6.2, y_length=4.2,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 24},
                  tips=False).shift(LEFT * 3.3 + UP * 0.2)
        graph = ax.plot(lambda x: x + 2, x_range=[0, 4.5], color=C_FUNC, stroke_width=5)
        hole = Dot(ax.c2p(2, 4), radius=0.11, color=BG).set_stroke(C_FUNC, 4)
        self.play(Create(ax), run_time=1)
        self.play(Create(graph), FadeIn(hole), run_time=1.5)
        self.say("The graph looks like a straight line... with one missing point at x = 2.")
        ques = Text("f(2) = ?", font_size=26, color=C_LEFT).next_to(hole, UP + LEFT, buff=0.15)
        self.play(FadeIn(ques))

        # moving point + table
        xt = ValueTracker(1.0)
        pt = always_redraw(lambda: Dot(ax.c2p(xt.get_value(), f(xt.get_value()) if abs(xt.get_value() - 2) > 1e-9 else 4),
                                       color=C_LEFT if xt.get_value() < 2 else C_RIGHT, radius=0.1))
        self.add(pt)
        hline = always_redraw(lambda: DashedLine(ax.c2p(xt.get_value(), 0),
                                                 ax.c2p(xt.get_value(), xt.get_value() + 2), color=C_DIM, stroke_width=2))
        yline = always_redraw(lambda: DashedLine(ax.c2p(0, xt.get_value() + 2),
                                                 ax.c2p(xt.get_value(), xt.get_value() + 2), color=C_DIM, stroke_width=2))
        self.add(hline, yline)

        self.say("Slide x in from the LEFT:  1, 1.9, 1.99, 1.999 ... and watch the height.")
        tbl_l = make_table(["x (left)", "f(x)"], [["1.9", "3.9"], ["1.99", "3.99"], ["1.999", "3.999"]],
                           col_w=2.0, font=26, row_h=0.46, header_color=C_LEFT, row_colors=[C_LEFT] * 3)
        tbl_r = make_table(["x (right)", "f(x)"], [["2.1", "4.1"], ["2.01", "4.01"], ["2.001", "4.001"]],
                           col_w=2.0, font=26, row_h=0.46, header_color=C_RIGHT, row_colors=[C_RIGHT] * 3)
        tbl_l.move_to(RIGHT * 3.5 + UP * 1.4)
        tbl_r.move_to(RIGHT * 3.5 + DOWN * 1.0)
        self.play(FadeIn(tbl_l[0]), Create(tbl_l[-1]))
        for i, xv in enumerate([1.9, 1.99, 1.999]):
            self.play(xt.animate.set_value(xv), run_time=1.3)
            self.play(FadeIn(tbl_l[i + 1], shift=LEFT * 0.2), run_time=0.5)
        self.say("From the left, the height heads to 4.", color=C_LEFT)

        self.play(xt.animate.set_value(3.0), run_time=1.0)
        self.say("Now start from the RIGHT:  3, 2.1, 2.01, 2.001 ...")
        self.play(FadeIn(tbl_r[0]), Create(tbl_r[-1]))
        for i, xv in enumerate([2.1, 2.01, 2.001]):
            self.play(xt.animate.set_value(xv), run_time=1.3)
            self.play(FadeIn(tbl_r[i + 1], shift=LEFT * 0.2), run_time=0.5)
        self.say("From the right, it ALSO heads to 4. Both sides agree.", color=C_RIGHT)
        target = Dot(ax.c2p(2, 4), radius=0.2, color=C_LIM, fill_opacity=0.35)
        self.play(Indicate(hole, scale_factor=2, color=C_LIM), FadeIn(target))
        ans = MathTex(r"\lim_{x\to2}\frac{x^2-4}{x-2}=4", font_size=46, color=C_LIM).move_to(RIGHT * 3.5 + UP * 3.1)
        self.play(Write(ans))
        self.wait(1)

        # ---------- algebra ----------
        self.clear_all()
        self.say("Why 4? Because the algebra explains the hole.")
        left = MathTex(r"\frac{x^2-4}{x-2}", font_size=56)
        right = MathTex(r"=\frac{", r"(x-2)", r"(x+2)", r"}{", r"(x-2)", r"}", font_size=56)
        full = VGroup(left, right).arrange(RIGHT, buff=0.2).move_to(UP * 1.0)
        self.play(Write(full))
        self.say("Cancel the common (x - 2). Allowed for every x EXCEPT x = 2, where it would be 0/0.")
        self.play(Create(Cross(right[1], stroke_color=C_LEFT, stroke_width=5)),
                  Create(Cross(right[4], stroke_color=C_LEFT, stroke_width=5)))
        simp = MathTex(r"=x+2\qquad (x\neq 2)", font_size=56, color=C_FUNC).next_to(full, DOWN, buff=0.5)
        self.play(Write(simp))
        self.say("So near x = 2 this is the plain line x + 2. And x + 2 at x = 2 is 4.")
        fin = MathTex(r"\lim_{x\to 2}(x+2)=4", font_size=56, color=C_LIM).next_to(simp, DOWN, buff=0.6)
        self.play(Write(fin))
        self.wait(2)

        # ---------- value at the point is irrelevant ----------
        self.clear_all()
        self.say("Big surprise: the limit does not care what happens AT the point itself.")
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 7, 1], x_length=6.2, y_length=4.2,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 24},
                  tips=False).shift(LEFT * 3.0 + UP * 0.2)
        graph = ax.plot(lambda x: x + 2, x_range=[0, 4.5], color=C_FUNC, stroke_width=5)
        hole = Dot(ax.c2p(2, 4), radius=0.11, color=BG).set_stroke(C_FUNC, 4)
        self.play(Create(ax), Create(graph), FadeIn(hole))
        cases = VGroup(
            Text("Case 1: f(2) undefined", font_size=26),
            Text("Case 2: f(2) = 7 (dot is displaced)", font_size=26),
            Text("Case 3: f(2) = 4 (hole is filled)", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 3.6 + UP * 1.0)
        lim_txt = MathTex(r"\lim_{x\to2}f(x)=4", font_size=44, color=C_LIM).next_to(cases, DOWN, buff=0.9)
        self.play(FadeIn(cases[0]), Write(lim_txt))
        dot7 = Dot(ax.c2p(2, 6.5), radius=0.1, color=C_LEFT)  # 7 is off-axis; show at top edge with arrow
        up_arrow = Arrow(ax.c2p(2, 5.6), ax.c2p(2, 6.7), color=C_LEFT, buff=0)
        lab7 = Text("7", font_size=26, color=C_LEFT).next_to(up_arrow, RIGHT, buff=0.1)
        self.play(FadeIn(cases[1]), FadeIn(dot7), FadeIn(up_arrow), FadeIn(lab7))
        self.say("The stray dot at 7 does not change where the rest of the graph is heading: still 4.")
        self.play(FadeOut(dot7), FadeOut(up_arrow), FadeOut(lab7), FadeIn(cases[2]),
                  hole.animate.set_fill(C_FUNC, opacity=1))
        self.say("Filling the hole at 4 changes nothing about the limit either. The limit is about the NEIGHBOURHOOD.")
        self.wait(1)
        self.clear_all()
        self.outro_card("lim f(x) as x -> a asks: what height is the graph heading to\nas x gets close to a (but is not equal to a)?",
                        "Left and right limits - when the two sides disagree")
