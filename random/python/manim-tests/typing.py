from manim import *

class Typing(Scene):
    def construct(self):
        text = Text("Hello World").scale(1.5)
        cursor = Rectangle(
            color = GREY_A,
            fill_color = GREY_A,
            fill_opacity = 1.0,
            height = 1.1,
            width = 0.5,
        ).move_to(text[0])

        self.play(TypeWithCursor(text, cursor))
        self.play(Blink(cursor, blinks=5))

# https://docs.manim.community/en/stable/reference/manim.animation.creation.TypeWithCursor.html