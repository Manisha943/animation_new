import turtle 
import math 
import colorsys
screen = turtle.Screen()
screen. bgcolor ("black")
screen. setup(800, 800)
screen. title("Neon Bloom")
pen = turtle. Turtle()
pen.speed (0)
pen.width (2)
pen.hideturtle()
screen.tracer (0)
h = 0
for frame in range (1200):
 pen.clear ()
 for i in range (720):
  t = math.radians (i)
  r = 180 * math.sin(6 * t + frame*0.05)
  x=r * math.cos (t)
  y = r * math.sin(t)
  color = colorsys.hsv_to_rgb((h + i / 720) % 1, 1, 1)
  pen.pencolor (color)
  pen.goto(x, y)
h += 0.003
screen.terminate