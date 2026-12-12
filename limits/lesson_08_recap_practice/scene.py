import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson08(Lesson):
    def construct(self):
        self.title_card(8, "The Big Picture + Practice", "Recap, cheat-sheet, and six problems to try")

        # ---------- big picture ----------
        centre = VGroup(Circle(radius=1.0, color=C_LIM, fill_color=C_LIM, fill_opacity=0.15),
                        Text("LIMIT", font_size=40, color=C_LIM, weight=BOLD)).move_to(UP * 0.2)
        self.play(FadeIn(centre, scale=0.7))
        self.say("Everything in calculus is built on one idea: where are the outputs HEADING?")
        d = VGroup(Rectangle(width=5.4, height=2.2, color=C_FUNC),
                   VGroup(Text("Derivative", font_size=30, color=C_FUNC, weight=BOLD),
                          MathTex(r"\lim_{h\to0}\frac{f(x+h)-f(x)}{h}", font_size=34),
                          Text("slope, speed, rate of change", font_size=20, color=C_DIM)).arrange(DOWN, buff=0.18)).move_to(LEFT * 4.2 + DOWN * 1.2)
        i = VGroup(Rectangle(width=5.4, height=2.2, color=C_RIGHT),
                   VGroup(Text("Integral", font_size=30, color=C_RIGHT, weight=BOLD),
                          MathTex(r"\lim_{n\to\infty}\sum f(x_k)\,\Delta x", font_size=34),
                          Text("area, total distance, total amount", font_size=20, color=C_DIM)).arrange(DOWN, buff=0.18)).move_to(RIGHT * 4.2 + DOWN * 1.2)
        c = VGroup(Rectangle(width=4.2, height=1.6, color=C_ACCENT),
                   VGroup(Text("Continuity", font_size=28, color=C_ACCENT, weight=BOLD),
                          MathTex(r"\lim_{x\to a}f(x)=f(a)", font_size=32),
                          Text("no jumps, no holes", font_size=20, color=C_DIM)).arrange(DOWN, buff=0.12)).move_to(UP * 2.5 + RIGHT * 4.6)
        self.play(FadeIn(d, shift=RIGHT * 0.3), Create(Arrow(centre.get_bottom() + LEFT * 0.5, d.get_top(), color=GREY_B, buff=0.1)))
        self.play(FadeIn(i, shift=LEFT * 0.3), Create(Arrow(centre.get_bottom() + RIGHT * 0.5, i.get_top(), color=GREY_B, buff=0.1)))
        self.play(FadeIn(c, shift=DOWN * 0.3), Create(Arrow(centre.get_right(), c.get_left(), color=GREY_B, buff=0.1)))
        self.wait(5)
        self.clear_all()

        # ---------- cheat-sheet ----------
        head = Text("Your limits cheat-sheet", font_size=40, color=C_ACCENT).to_edge(UP, buff=0.5)
        self.play(FadeIn(head))
        items = [
            (r"\lim_{x\to a}f(x)=L\iff \text{left}=\text{right}=L", "exists only if both sides agree"),
            (r"\text{polynomial / nice } f:\ \lim_{x\to a}f(x)=f(a)", "just substitute"),
            (r"\tfrac00:\ \text{factor \& cancel, or rationalise}", "then substitute again"),
            (r"\lim_{x\to a}\frac{x^n-a^n}{x-a}=n\,a^{n-1}", "n terms, each a^(n-1)"),
            (r"\lim_{x\to0}\frac{\sin x}{x}=1,\quad \lim_{x\to0}\frac{\tan x}{x}=1", "x in radians!"),
            (r"\lim_{x\to0}\frac{\sin kx}{x}=k", "pull out the k"),
        ]
        grp = VGroup()
        for m, note in items:
            grp.add(VGroup(MathTex(m, font_size=34), Text(note, font_size=22, color=C_DIM)).arrange(RIGHT, buff=0.5))
        grp.arrange(DOWN, aligned_edge=LEFT, buff=0.38).next_to(head, DOWN, buff=0.5)
        grp.shift(LEFT * (grp.get_left()[0] + 6.4))
        for row in grp:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.8)
            self.wait(1.3)
        self.wait(3)
        self.clear_all()

        # ---------- practice ----------
        intro = VGroup(Text("Your turn!", font_size=54, color=C_LIM, weight=BOLD),
                       Text("Six problems. Pause the video, solve on paper, then watch the solution.",
                            font_size=28)).arrange(DOWN, buff=0.4)
        self.play(FadeIn(intro, shift=UP * 0.2))
        self.wait(3)
        self.play(FadeOut(intro))

        problems = [
            (r"\lim_{x\to3}\frac{x^2-9}{x-3}", "Hint: substitute first. Got 0/0? Factor.",
             [r"\frac{(x-3)(x+3)}{x-3}=x+3", r"\to 3+3=6"], "6"),
            (r"\lim_{x\to1}\frac{x^5-1}{x-1}", "Hint: standard limit with a = 1, n = 5.",
             [r"\text{Use } \frac{x^n-a^n}{x-a}\to n\,a^{n-1}", r"5\cdot1^4=5"], "5"),
            (r"\lim_{x\to0}\frac{\sin3x}{x}", "Hint: make the bottom 3x.",
             [r"3\cdot\frac{\sin3x}{3x}", r"\to3\cdot1=3"], "3"),
            (r"\lim_{x\to0}\frac{\sin5x}{\sin2x}", "Hint: write it as (sin5x / 5x) x (2x / sin2x) x (5/2).",
             [r"\frac{\sin5x}{5x}\cdot\frac{2x}{\sin2x}\cdot\frac52", r"\to1\cdot1\cdot\frac52=\frac52"], r"\frac52"),
            (r"\lim_{x\to2}\frac{|x-2|}{x-2}", "Hint: check the left and the right separately.",
             [r"x\to2^-:\ \frac{-(x-2)}{x-2}=-1\qquad x\to2^+:\ +1", r"-1\neq+1"], r"\text{does not exist}"),
            (r"\lim_{x\to0}\frac{\sqrt{4+x}-2}{x}", "Hint: multiply top and bottom by sqrt(4+x) + 2.",
             [r"\frac{(4+x)-4}{x(\sqrt{4+x}+2)}=\frac{1}{\sqrt{4+x}+2}", r"\to\frac{1}{2+2}=\frac14"], r"\frac14"),
        ]
        for no, (q, hint, steps, ans) in enumerate(problems, start=1):
            tag = Text(f"Problem {no} of 6", font_size=26, color=C_ACCENT).to_edge(UP, buff=0.5)
            qq = MathTex(q, font_size=60).move_to(UP * 2.0)
            self.play(FadeIn(tag), Write(qq))
            self.say("Pause and try it!  (the bar shows the thinking time)", color=C_LIM)
            bar = Rectangle(width=6, height=0.18, fill_color=C_LIM, fill_opacity=1, stroke_width=0).move_to(UP * 0.5)
            frame = Rectangle(width=6, height=0.18, stroke_color=C_DIM, stroke_width=2).move_to(bar)
            self.add(frame)
            self.play(FadeIn(bar), run_time=0.3)
            self.play(bar.animate.stretch_to_fit_width(0.001, about_edge=LEFT), run_time=9, rate_func=linear)
            self.play(FadeOut(bar), FadeOut(frame), run_time=0.3)
            self.say(hint)
            self.wait(1.5)
            out = VGroup(*[MathTex(s_, font_size=38) for s_ in steps]).arrange(DOWN, buff=0.3).next_to(qq, DOWN, buff=0.45)
            for o in out:
                self.play(Write(o))
                self.wait(1)
            res = MathTex(r"=" + ans, font_size=56, color=C_LIM).next_to(out, DOWN, buff=0.35)
            self.play(Write(res))
            self.wait(2.5)
            self.play(FadeOut(VGroup(tag, qq, out, res)))
        self.unsay()

        # ---------- finish ----------
        fin = VGroup(Text("You now know what a limit is.", font_size=44, color=C_LIM, weight=BOLD),
                     Text("Next stop: derivatives (rules like d/dx of x^n) and integrals.", font_size=30),
                     Text("Everything there is built on what you learnt here.", font_size=30, color=C_DIM)).arrange(DOWN, buff=0.5)
        self.play(FadeIn(fin, shift=UP * 0.2))
        self.wait(5)
        self.play(FadeOut(fin))
