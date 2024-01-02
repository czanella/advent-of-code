import sys
from itertools import combinations

EXPANSION = 1000000


def is_empty_row(input):
  return all(map(lambda x:x == '.', input))

def columns(galaxy_map):
  for i in range(len(galaxy_map[0])):
    yield map(lambda x:x[i], galaxy_map)

def items_between(input, a, b):
  min_value = min(a, b)
  max_value = max(a, b)
  return len(list(filter(lambda x:x > min_value and x < max_value, input)))

galaxy_map = list(map(lambda x:list(x.strip()), sys.stdin))

empty_rows = list(
  map(
    lambda x:x[0],
    filter(
      lambda x:is_empty_row(x[1]),
      enumerate(galaxy_map),
    ),
  ),
)

empty_columns = list(
  map(
    lambda x:x[0],
    filter(
      lambda x:is_empty_row(x[1]),
      enumerate(columns(galaxy_map)),
    ),
  ),
)

galaxies = []
for y, galaxy_row in enumerate(galaxy_map):
  for x, galaxy_point in enumerate(galaxy_row):
    if galaxy_point == '#':
      galaxies.append((x, y))

result = 0
for a, b in combinations(galaxies, 2):
  result += abs(a[0] - b[0]) + items_between(empty_columns, a[0], b[0]) * (EXPANSION - 1)
  result += abs(a[1] - b[1]) + items_between(empty_rows, a[1], b[1]) * (EXPANSION - 1)

print(result)
