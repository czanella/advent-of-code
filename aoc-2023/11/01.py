import sys
from itertools import combinations


def expand_row(galaxy_map):
  for row in galaxy_map:
    yield row
    if all(map(lambda x:x == '.', row)):
      yield row

def transpose(galaxy_map):
  for i in range(len(galaxy_map[0])):
    yield list(map(lambda x:x[i], galaxy_map))

galaxy_map = list(map(lambda x:list(x.strip()), sys.stdin))
galaxy_map = list(expand_row(galaxy_map))
galaxy_map = list(transpose(galaxy_map))
galaxy_map = list(expand_row(galaxy_map))
galaxy_map = list(transpose(galaxy_map))

galaxies = []
for y, galaxy_row in enumerate(galaxy_map):
  for x, galaxy_point in enumerate(galaxy_row):
    if galaxy_point == '#':
      galaxies.append((x, y))

result = 0
for a, b in combinations(galaxies, 2):
  result += abs(a[0] - b[0]) + abs(a[1] - b[1])

print(result)
