import re

WIDTH = 101
HEIGHT = 103

class Robot():
  def __init__(self, px=0, py=0, vx=0, vy=0):
    self.px = px
    self.py = py
    self.vx = vx
    self.vy = vy

  def move(self, steps=0):
    return (
      (self.px + self.vx * steps) % WIDTH,
      (self.py + self.vy * steps) % HEIGHT,
    )

def paint_robots(robots, steps=0):
  positions = set(robot.move(steps) for robot in robots)
  return '\n'.join(
    ''.join('*' if (j,i) in positions else '.' for j in range(WIDTH))
    for i in range(HEIGHT)
  )

robots = []
for row in map(lambda r:r.strip(), open('./input.txt')):
  px, py, vx, vy = map(int, re.findall(r'-?\d+', row))
  robots.append(Robot(px=px, py=py, vx=vx, vy=vy))

found = False
for i in range(10000):
  picture = paint_robots(robots, i)
  if re.findall(r'\*{15}', picture):
    print(picture)
    print(i)
    found = True
    break

if not found:
  print('Sorry')
