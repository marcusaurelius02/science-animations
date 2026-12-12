import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import *


class Lesson04(Lesson):
    def construct(self):
        self.title_card(4, "The Limit Toolkit", "Stop guessing from tables - compute limits properly")

        # ---------- limit laws ----------
        self.say("Tables are great for intuition, but slow. Good news: limits obey friendly rules.")
        given = VGroup(MathTex(r"\lim_{x\to a}f(x)=3", font_size=48, color=C_FUNC),
                       MathTex(r"\lim_{x\to a}g(x)=2", font_size=48, color=C_LEFT)).arrange(RIGHT, buff=1.2).to_edge(UP, buff=0.6)
        self.play(Write(given))
        self.say("Suppose f heads to 3 and g heads to 2 as x -> a. Then...")
        laws = [
            (r"\lim\,[f(x)+g(x)]=3+2=5", "Sum:  limit of a sum = sum of limits"),
            (r"\lim\,[f(x)-g(x)]=3-2=1", "Difference"),
            (r"\lim\,[f(x)\cdot g(x)]=3\cdot2=6", "Product"),
            (r"\lim\,\frac{f(x)}{g(x)}=\frac32", "Quotient (only if the bottom limit is NOT 0)"),
            (r"\lim\,[c\cdot f(x)]=c\cdot3", "Constant multiple"),
        ]
        grp = VGroup()
        for m, d in laws:
            row = VGroup(MathTex(m, font_size=38), Text(d, font_size=22, color=C_DIM)).arrange(RIGHT, buff=0.6)
            grp.add(row)
        grp.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.2)
        for row in grp:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.9)
            self.wait(0.8)
        self.say("Result: for nice functions (polynomials, sin, cos ...) you can just SUBSTITUTE x = a.", color=C_LIM)
        self.wait(1)
        self.clear_all()

        # ---------- strategy ----------
        self.say("Your game plan for every limit problem:")
        b1 = VGroup(RoundedRectangle(width=3.4, height=1.3, color=C_FUNC), Text("1. Substitute\nx = a", font_size=26)).move_to(LEFT * 4.5 + UP * 0.8)
        b2 = VGroup(RoundedRectangle(width=3.4, height=1.3, color=C_RIGHT), Text("Got a number?\nDONE.", font_size=26, color=C_RIGHT)).move_to(RIGHT * 0.5 + UP * 2.0)
        b3 = VGroup(RoundedRectangle(width=4.6, height=1.3, color=C_LEFT), Text("Got 0/0 ?\n(a puzzle, not an answer)", font_size=24, color=C_LEFT)).move_to(RIGHT * 0.5 + DOWN * 0.4)
        b4 = VGroup(RoundedRectangle(width=3.8, height=1.5, color=C_LIM), Text("2. Simplify:\nfactor & cancel, or\nrationalise", font_size=24, color=C_LIM)).move_to(RIGHT * 4.8 + DOWN * 0.4)
        b5 = Text("3. Substitute again", font_size=26, color=C_FUNC).move_to(RIGHT * 4.8 + DOWN * 2.2)
        self.play(FadeIn(b1))
        self.play(GrowArrow(Arrow(b1.get_right(), b2.get_left(), buff=0.1, color=GREY_B)), FadeIn(b2))
        self.play(GrowArrow(Arrow(b1.get_right(), b3.get_left(), buff=0.1, color=GREY_B)), FadeIn(b3))
        self.play(GrowArrow(Arrow(b3.get_right(), b4.get_left(), buff=0.1, color=GREY_B)), FadeIn(b4))
        self.play(GrowArrow(Arrow(b4.get_bottom(), b5.get_top(), buff=0.1, color=GREY_B)), FadeIn(b5))
        self.say("0/0 means 'we have not simplified enough yet'. It is NOT zero and NOT 1.", wait=2)
        self.clear_all()

        # ---------- example A: factor ----------
        self.say("Example 1:  limit of (x^2 - 9)/(x - 3)  as x -> 3.   Step 1: substitute.")
        e = MathTex(r"\lim_{x\to3}\frac{x^2-9}{x-3}", font_size=60).move_to(UP * 2)
        self.play(Write(e))
        s1 = MathTex(r"\to\ \frac{9-9}{3-3}=\frac00\quad\text{puzzle!}", font_size=44, color=C_LEFT).next_to(e, DOWN, buff=0.4)
        self.play(Write(s1))
        self.say("Step 2: factor the top.   x^2 - 9 = (x - 3)(x + 3).   Cancel (x - 3).")
        s2 = MathTex(r"=\lim_{x\to3}\frac{(x-3)(x+3)}{(x-3)}=\lim_{x\to3}(x+3)", font_size=44).next_to(s1, DOWN, buff=0.4)
        self.play(Write(s2))
        self.say("Step 3: substitute again.")
        s3 = MathTex(r"=3+3=6", font_size=52, color=C_LIM).next_to(s2, DOWN, buff=0.4)
        self.play(Write(s3))
        self.wait(2)
        self.clear_all()

        # ---------- example B: rationalise ----------
        self.say("Example 2 (roots!):   limit of ( sqrt(x+1) - 1 ) / x   as x -> 0.")
        e = MathTex(r"\lim_{x\to0}\frac{\sqrt{x+1}-1}{x}", font_size=60).move_to(UP * 2.2)
        self.play(Write(e))
        s1 = MathTex(r"\to\ \frac{1-1}{0}=\frac00\quad\text{puzzle again}", font_size=40, color=C_LEFT).next_to(e, DOWN, buff=0.35)
        self.play(Write(s1))
        self.say("Trick: multiply top and bottom by the 'partner'  sqrt(x+1) + 1.   (a-b)(a+b) = a^2 - b^2")
        s2 = MathTex(r"=\lim\frac{(\sqrt{x+1}-1)(\sqrt{x+1}+1)}{x(\sqrt{x+1}+1)}=\lim\frac{(x+1)-1}{x(\sqrt{x+1}+1)}",
                     font_size=36).next_to(s1, DOWN, buff=0.35)
        self.play(Write(s2))
        s3 = MathTex(r"=\lim_{x\to0}\frac{x}{x(\sqrt{x+1}+1)}=\lim_{x\to0}\frac{1}{\sqrt{x+1}+1}", font_size=40).next_to(s2, DOWN, buff=0.35)
        self.say("The x on top and bottom cancel.  Now substitute x = 0.")
        self.play(Write(s3))
        s4 = MathTex(r"=\frac{1}{\sqrt{1}+1}=\frac12", font_size=52, color=C_LIM).next_to(s3, DOWN, buff=0.35)
        self.play(Write(s4))
        self.wait(1)
        # numeric sanity check
        self.play(*[FadeOut(m) for m in (e, s1, s2, s3)], s4.animate.move_to(UP * 2.3))
        self.say("Sanity check with a table - the numbers really do head to 0.5:")
        rows = []
        for x in [0.1, 0.01, 0.001, 0.0001]:
            rows.append([f"{x:g}", f"{(math.sqrt(x + 1) - 1) / x:.5f}"])
        tbl = make_table(["x", "f(x)"], rows, col_w=2.4, font=28, row_h=0.5).move_to(DOWN * 0.2)
        self.play(FadeIn(tbl[0]), Create(tbl[-1]))
        for i in range(1, 5):
            self.play(FadeIn(tbl[i], shift=UP * 0.15), run_time=0.7)
        self.wait(2)
        self.clear_all()

        # ---------- mistakes ----------
        head = Text("Two classic mistakes", font_size=40, color=C_ACCENT).to_edge(UP, buff=0.7)
        m1 = VGroup(Text("X", font_size=40, color=C_LEFT, weight=BOLD),
                    Text("Writing 0/0 = 0 (or = 1). It is undetermined - simplify first.", font_size=28)).arrange(RIGHT, buff=0.4)
        m2 = VGroup(Text("X", font_size=40, color=C_LEFT, weight=BOLD),
                    Text("Cancelling TERMS instead of FACTORS:   (x+3)/3  is not  x+1.", font_size=28)).arrange(RIGHT, buff=0.4)
        VGroup(m1, m2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).next_to(head, DOWN, buff=1.0)
        self.play(FadeIn(head))
        self.play(FadeIn(m1, shift=RIGHT * 0.3))
        self.wait(2.5)
        self.play(FadeIn(m2, shift=RIGHT * 0.3))
        self.wait(3.5)
        self.clear_all()
        self.outro_card("Substitute first. If you get 0/0, factor or rationalise,\nthen substitute again.",
                        "Standard limits: sin x / x  and  (x^n - a^n)/(x - a)")
