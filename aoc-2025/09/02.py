from itertools import pairwise, chain, combinations
from collections import defaultdict

def intersect(a1, a2, b1, b2):
  return a2 >= b1 and a1 <= b2

def in_rectangle(x, y, rectangle):
  return x >= rectangle["x"][0] and \
    x <= rectangle["x"][1] and \
    y >= rectangle["y"][0] and \
    y <= rectangle["y"][1]

points = [tuple(map(int, row.strip().split(','))) for row in open('./sample.txt')]

horizontal_segments = defaultdict(lambda:{ "start": [], "end": [] })
for s in chain(pairwise(points), [(points[-1], points[0])]):
  if s[0][1] != s[1][1]:
    continue
  y = s[0][1]
  if s[0][0] < s[1][0]:
    horizontal_segments[y]["start"].append(s)
  else:
    horizontal_segments[y]["end"].append(s)

horizontal_segments = sorted(horizontal_segments.items())
open_rectangles = []
result = 0

for y, segments in horizontal_segments:
  # Check which rectangles have been closed (includes checking best area)
  for rectangle_y, rectangle_x in open_rectangles:
    for segment in segments:
      if intersect(*rectangle_x, *segment):
        rectangle = { "x": rectangle_x, "y": (y, rectangle_y) }
        for a, b in combinations(points, 2):
          if in_rectangle(a) and in_rectangle(b):
            result = max(result, (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1))
        break

  # Check which new open rectangles starts have ben generated
  # Intersect end segments with open rectangles to reduce them
  pass