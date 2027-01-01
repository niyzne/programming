from manim import *

class CreateCircle(Scene):
    def construct(self):
        circle = Circle()
        circle.set_fill(BLUE, opacity=1)

        square1 = Square()
        square1.set_fill(RED, opacity=1)

        square2 = Square()
        square2.set_fill(GREEN, opacity=1)

        square3 = Square()
        square3.set_fill(YELLOW, opacity=1)

        square1.next_to(circle, RIGHT, buff=0.5)
        square2.next_to(circle, LEFT, buff=0.5)

        self.play(Create(circle), Create(square1), Create(square2))
        self.play(Transform(circle, square3))
        self.play(
            square1.animate.set_fill(PINK, opacity=0.5),
            square2.animate.set_fill(BLUE, opacity=0.5),
            square3.animate.set_fill(ORANGE, opacity=0.5)
        )

# https://docs.manim.community/en/stable/tutorials/quickstart.html