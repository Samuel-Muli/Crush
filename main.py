"""
Enhanced Turtle Heart Drawing
Features: customizable parameters, beating animation, message, 
mathematical curve, sparkles, and OOP structure.
"""

import turtle
import math
import time
import random
import colorsys


# ─────────────────────────────────────────────
# 1. OOP Structure — Heart class
# ─────────────────────────────────────────────
class Heart(turtle.Turtle):
    """A Turtle subclass that knows how to draw itself."""

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.speed(0)
        self.pensize(3)

    # ── 4. Mathematical Heart Curve (parametric) ──
    def draw_math_heart(self, scale=15, outline="red", fill="pink", x=0, y=0):
        """Draw a smooth heart using the classic parametric equations."""
        self.color(outline, fill)
        self.penup()
        # Find starting point
        t0 = math.radians(0)
        sx = 16 * math.sin(t0) ** 3
        sy = (13 * math.cos(t0) - 5 * math.cos(2 * t0)
              - 2 * math.cos(3 * t0) - math.cos(4 * t0))
        self.goto(x + sx * scale, y + sy * scale)
        self.pendown()
        self.begin_fill()
        for deg in range(0, 361, 2):
            rad = math.radians(deg)
            px = 16 * math.sin(rad) ** 3
            py = (13 * math.cos(rad) - 5 * math.cos(2 * rad)
                  - 2 * math.cos(3 * rad) - math.cos(4 * rad))
            self.goto(x + px * scale, y + py * scale)
        self.end_fill()

    # ── Original arc-based heart (kept for reference) ──
    def _arc(self):
        for _ in range(200):
            self.right(1)
            self.forward(1)

    def draw_arc_heart(self, size=1, outline="red", fill="pink", x=0, y=0):
        """Draw the original arc-based heart, with a size scale factor."""
        length = 111.65 * size
        self.color(outline, fill)
        self.penup()
        self.goto(x, y)
        self.setheading(0)
        self.pendown()
        self.begin_fill()
        self.left(140)
        self.forward(length)
        self._arc()
        self.left(120)
        self._arc()
        self.forward(length)
        self.end_fill()


# ─────────────────────────────────────────────
# 2. Beating Animation
# ─────────────────────────────────────────────
def beating_heart(heart: Heart, beats=6, base_scale=14, bg="black"):
    """Pulse the heart by redrawing it at alternating scales."""
    screen = turtle.Screen()
    screen.tracer(0)                     # turn off auto-update
    for i in range(beats):
        heart.clear()
        scale = base_scale + (2 if i % 2 == 0 else 0)   # big / small
        heart.draw_math_heart(scale=scale, outline="red", fill="crimson")
        screen.update()
        time.sleep(0.35)
    # Leave at normal size
    heart.clear()
    heart.draw_math_heart(scale=base_scale, outline="red", fill="pink")
    screen.update()
    screen.tracer(1)


# ─────────────────────────────────────────────
# 3. Write a Message
# ─────────────────────────────────────────────
def write_message(text="I ♥ Python", color="white", x=0, y=-220,
                  font=("Arial", 22, "bold")):
    """Stamp a centred message on the canvas."""
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.color(color)
    pen.goto(x, y)
    pen.write(text, align="center", font=font)


# ─────────────────────────────────────────────
# 5. Sparkles around the heart
# ─────────────────────────────────────────────
def draw_sparkles(n=40, radius_range=(180, 280)):
    """Scatter small glowing dots around the heart."""
    spark = turtle.Turtle()
    spark.hideturtle()
    spark.penup()
    spark.speed(0)
    for _ in range(n):
        angle = random.uniform(0, 360)
        dist  = random.uniform(*radius_range)
        sx    = dist * math.cos(math.radians(angle))
        sy    = dist * math.sin(math.radians(angle))
        spark.goto(sx, sy)
        # Rainbow sparkle colours
        hue   = random.random()
        r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 1.0)
        spark.color(r, g, b)
        size  = random.randint(3, 8)
        spark.dot(size)


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
def main():
    screen = turtle.Screen()
    screen.title("Enhanced Heart ♥")
    screen.bgcolor("black")
    screen.setup(width=700, height=700)

    heart = Heart()

    # ── Beating animation (6 pulses) ──
    beating_heart(heart, beats=6, base_scale=14)

    # ── Sparkles ──
    draw_sparkles(n=50)

    # ── Message ──
    write_message("Happy Coding!  ♥")

    turtle.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()