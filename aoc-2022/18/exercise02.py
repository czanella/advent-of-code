import re
from typing import Tuple, Set, List

NUMBER = re.compile(r'\d+')

def add_tuples(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> Tuple[int, int, int]:
  return tuple(map(sum, zip(a, b)))

directions: List[Tuple[int, int, int]] = [
  (1, 0, 0),
  (0, 1, 0),
  (0, 0, 1),
  (-1, 0, 0),
  (0, -1, 0),
  (0, 0, -1),
]

cubes: Set[Tuple[int, int, int]] = set(
  tuple(map(int, NUMBER.findall(line))) for line in open(0)
)

min_x = min(cube[0] for cube in cubes) - 1
max_x = max(cube[0] for cube in cubes) + 1
min_y = min(cube[1] for cube in cubes) - 1
max_y = max(cube[1] for cube in cubes) + 1
min_z = min(cube[2] for cube in cubes) - 1
max_z = max(cube[2] for cube in cubes) + 1

count = 0
queue = [(min_x, min_y, min_z)]
visited: Set[Tuple[int, int, int]] = set()
while queue:
  current = queue[0]
  queue = queue[1:]
  if current in visited:
    continue
  visited.add(current)
  for direction in directions:
    next = add_tuples(current, direction)
    if next[0] < min_x or \
      next[0] > max_x or \
      next[1] < min_y or \
      next[1] > max_y or \
      next[2] < min_z or \
      next[2] > max_z:
      continue
    if next in cubes:
      count += 1
    else:
      queue.append(next)

print(count)