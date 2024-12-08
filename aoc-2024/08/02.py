from collections import defaultdict
from itertools import combinations

class Vec(tuple):
  def __add__(self, other):
    return Vec(map(sum, zip(self, other)))

  def __sub__(self, other):
    return Vec(map(lambda x:x[0] - x[1], zip(self, other)))

  def __mul__(self, other):
    if not isinstance(other, int):
      raise ValueError('Can only multiply a Vec with an int')
    return Vec(map(lambda x:x*other, self))

  def __rmul__(self, other):
    return self.__mul__(other)

width = -1
height = -1
antennas = defaultdict(lambda:set())

def is_inside(point):
  return point[0] >= 0 and point[1] >= 0 and point[0] < height and point[1] < width

for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  height = max(height, i + 1)
  width = max(width, len(row))
  for j, letter in enumerate(row):
    if letter != '.':
      antennas[letter].add(Vec((i, j)))

points = set()
for antenna_type, positions in antennas.items():
  for a, b in combinations(positions, 2):
    d = b - a
    x = 0
    while is_inside(point := (a + x * d)):
      points.add(point)
      x += 1
    x = -1
    while is_inside(point := (a + x * d)):
      points.add(point)
      x -= 1

print(len(points))
