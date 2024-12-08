from collections import defaultdict
from itertools import permutations

class Vector(tuple):
  def __sum__(self, other):
    return Vector(map(sum, zip(self, other)))

  def __sub__(self, other):
    return Vector(map(lambda x:x[0] - x[1], zip(self, other)))

width = -1
height = -1
antennas = defaultdict(lambda:set())

for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  height = max(height, i + 1)
  width = max(width, len(row))
  for j, letter in enumerate(row):
    if letter != '.':
      antennas[letter].add(Vector((i, j)))

points = set()
for antenna_type, positions in antennas.items():
  for a, b in permutations(positions, 2):
    point = a - (b - a)
    if point[0] >= 0 and point[1] >= 0 and point[0] < height and point[1] < width:
      points.add(point)

print(len(points))
