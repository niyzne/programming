from manim import *

class AnimatedBoundaryExample(Scene):
    def construct(self):
        text = Text("67")
        boundary = AnimatedBoundary(text, colors=[BLUE, YELLOW], cycle_rate=100)
        self.add(text, boundary)
        self.wait(2)

# https://docs.manim.community/en/stable/reference/manim.animation.changing.AnimatedBoundary.html