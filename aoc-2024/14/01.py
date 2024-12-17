import re
from collections import defaultdict
from functools import reduce

WIDTH = 101
HEIGHT = 103
STEPS = 100

HALF_WIDTH = WIDTH // 2
HALF_HEIGHT = HEIGHT // 2

result = defaultdict(lambda:0)
for row in map(lambda r:r.strip(), open('./input.txt')):
  px, py, vx, vy = map(int, re.findall(r'-?\d+', row))
  x = (px + vx * STEPS) % WIDTH
  y = (py + vy * STEPS) % HEIGHT
  if x == HALF_WIDTH or y == HALF_HEIGHT:
    continue
  result[(x // (HALF_WIDTH + 1), y // (HALF_HEIGHT + 1))] += 1

print(reduce(lambda a,b:a*b, result.values()))
