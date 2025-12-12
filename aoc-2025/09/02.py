from itertools import pairwise, chain, combinations
from collections import defaultdict

START = 0
END = 1

def intersect(a1, a2, b1, b2):
  return a2 >= b1 and a1 <= b2

def in_rectangle(x, y, rectangle):
  return x >= rectangle["x"][0] and \
    x <= rectangle["x"][1] and \
    y >= rectangle["y"][0] and \
    y <= rectangle["y"][1]

def slice_interval(interval, slices):
  for slice in slices:
    if intersect(*interval, *slice):
      if interval[0] < slice[0]:
        yield (interval[0], slice[0]-1)
      if slice[1] < interval[1]:
        interval = (slice[1]+1, interval[1])
      else:
        interval = None
        break
  if interval:
    yield interval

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
    for segment in segments["end"]:
      if intersect(*rectangle_x, segment[0][0], segment[1][0]):
        rectangle = { "x": rectangle_x, "y": (y, rectangle_y) }
        for a, b in combinations(points, 2):
          if in_rectangle(*a, rectangle) and in_rectangle(*b, rectangle):
            result = max(result, (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1))
        break

  # Add new open rectangles
  if segments["start"]:
    intervals = []
    for a, b in chain(
      map(lambda r: r[1], open_rectangles),
      map(lambda s: (s[0][0], s[1][0]), segments["start"]),
    ):
      intervals.append((a, START))
      intervals.append((b, END))
    intervals.sort()

    interval_count = 0
    interval_start = None
    for pos, type in intervals:
      if interval_count == 0:
        interval_start = pos
      if type == START:
        interval_count += 1
      else:
        interval_count -= 1
        if interval_count == 0:
          open_rectangles.append((y, (interval_start, pos)))
  
  # Intersect end segments with open rectangles to reduce them
  if segments["end"]:
    new_open_rectangles = []
    for rectangle_y, rectangle_x in open_rectangles:
      knives = sorted((x[1][0], x[0][0]) for x in segments["end"])
      new_slices = list(slice_interval(rectangle_x, knives))
      for new_slice in new_slices:
        new_open_rectangles.append((rectangle_y, new_slice))
    open_rectangles = new_open_rectangles
  print(open_rectangles)
  print('---------')

print(result)
