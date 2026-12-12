import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson01(Lesson):
    def construct(self):
        self.title_card(1, "Getting Close Without Touching", "The one big idea behind every limit")

        # ---------- Part A: the wall ----------
        self.say("Imagine you are walking towards a wall, 1 metre away.")
        nl = NumberLine(x_range=[0, 1, 0.25], length=10, include_numbers=False,
                        include_tip=False, color=GREY_B).shift(UP * 1.7)
        labs = VGroup(*[MathTex(s, font_size=30).next_to(nl.n2p(v), DOWN, buff=0.2)
                        for v, s in [(0, "0"), (0.5, r"\tfrac12"), (1, "1")]])
        wall = Rectangle(width=0.25, height=1.3, fill_color=GREY, fill_opacity=1, stroke_width=0)
        wall.move_to(nl.n2p(1) + RIGHT * 0.12 + UP * 0.5)
        wall_t = Text("wall", font_size=24, color=GREY_B).next_to(wall, UP, buff=0.1)
        runner = Dot(nl.n2p(0), color=C_LIM, radius=0.15)
        you = Text("you", font_size=24, color=C_LIM)
        you.add_updater(lambda m: m.next_to(runner, UP, buff=0.2))
        self.play(Create(nl), FadeIn(labs), FadeIn(wall), FadeIn(wall_t), FadeIn(runner), FadeIn(you))
        self.say("Rule of the game: every step, you walk HALF of the distance that is left.", wait=1.0)

        gap = Line(nl.n2p(0), nl.n2p(1), color=C_LEFT, stroke_width=9)
        self.play(Create(gap))
        rows = [["step", "you are at", "still to go"]]
        pos_txt = ["1/2", "3/4", "7/8", "15/16", "31/32", "63/64"]
        gap_txt = ["1/2", "1/4", "1/8", "1/16", "1/32", "1/64"]
        for k in range(6):
            rows.append([str(k + 1), pos_txt[k], gap_txt[k]])
        tbl = make_table(rows[0], rows[1:], col_w=2.6, font=24, row_h=0.4).move_to(DOWN * 1.0)
        self.play(FadeIn(tbl[0]), Create(tbl[-1]))
        for k in range(6):
            new = 1 - 1 / 2 ** (k + 1)
            newgap = Line(nl.n2p(new), nl.n2p(1), color=C_LEFT, stroke_width=9)
            self.play(runner.animate.move_to(nl.n2p(new)), Transform(gap, newgap),
                      FadeIn(tbl[k + 1], shift=RIGHT * 0.2), run_time=0.9 if k < 3 else 0.6)
            if k == 1:
                self.say("Notice: the gap shrinks every time. 1/2, 1/4, 1/8, 1/16 ...")
        self.say("Do you ever touch the wall? No. But how close do you get?", wait=1.0)
        self.say("As close as you like! Want a gap smaller than 0.000001 m? Just take enough steps.", wait=2.0)
        for k in range(7, 14):
            new = 1 - 1 / 2 ** k
            self.play(runner.animate.move_to(nl.n2p(new)),
                      Transform(gap, Line(nl.n2p(new), nl.n2p(1), color=C_LEFT, stroke_width=9)),
                      run_time=0.25)

        self.play(FadeOut(tbl))
        pos = MathTex(r"\text{position after } n \text{ steps} = 1-\frac{1}{2^n}", font_size=40)
        pos.move_to(DOWN * 0.4)
        self.play(Write(pos))
        self.say("We say: the positions are heading towards 1. That target is called the LIMIT.", wait=1.5)
        lim = MathTex(r"\lim_{n\to\infty}\left(1-\frac{1}{2^n}\right)=1", font_size=48, color=C_LIM)
        lim.move_to(DOWN * 1.6)
        self.play(Write(lim))
        self.wait(2)

        # ---------- big idea ----------
        self.clear_all()
        box = Text("A limit is about where you are HEADING,\nnot where you are standing.",
                   font_size=38, color=C_LIM, line_spacing=1.1)
        self.play(Write(box), run_time=2)
        self.wait(3)
        self.play(FadeOut(box))

        # ---------- Part B: the same idea for a function ----------
        self.say("Now the same idea, but with a function:  f(x) = 2x + 1,  as x gets close to 3.")
        f = MathTex(r"f(x)=2x+1", font_size=48).to_edge(UP, buff=0.6)
        self.play(Write(f))
        left_rows = [["x", "f(x)"], ["2.9", "6.8"], ["2.99", "6.98"], ["2.999", "6.998"]]
        right_rows = [["x", "f(x)"], ["3.1", "7.2"], ["3.01", "7.02"], ["3.001", "7.002"]]
        tl = make_table(left_rows[0], left_rows[1:], col_w=2.0, font=30, row_h=0.55,
                        header_color=C_LEFT, row_colors=[C_LEFT] * 3).move_to(LEFT * 3.3 + DOWN * 0.3)
        tr = make_table(right_rows[0], right_rows[1:], col_w=2.0, font=30, row_h=0.55,
                        header_color=C_RIGHT, row_colors=[C_RIGHT] * 3).move_to(RIGHT * 3.3 + DOWN * 0.3)
        hl = Text("x creeps up to 3 from below", font_size=24, color=C_LEFT).next_to(tl, UP, buff=0.4)
        hr = Text("x creeps down to 3 from above", font_size=24, color=C_RIGHT).next_to(tr, UP, buff=0.4)
        self.play(FadeIn(hl), FadeIn(hr), FadeIn(tl[0]), FadeIn(tr[0]), Create(tl[-1]), Create(tr[-1]))
        for i in range(1, 4):
            self.play(FadeIn(tl[i], shift=RIGHT * 0.2), FadeIn(tr[i], shift=LEFT * 0.2), run_time=0.8)
        self.say("From both sides, the outputs head towards 7.", wait=1.0)
        ans = MathTex(r"\lim_{x\to 3}\,(2x+1)=7", font_size=52, color=C_LIM).move_to(DOWN * 2.1)
        self.play(Write(ans))
        self.wait(2)

        self.say("Here it matches f(3) = 7, which is boring. Next lesson: what if f(3) isn't even allowed?", wait=2)
        self.clear_all()
        self.outro_card("A limit is the value the outputs are heading towards,\nnot necessarily the value at the point.",
                        "Holes in the graph")
