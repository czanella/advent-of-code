import re
from typing import Tuple, Set, List

NUMBER = re.compile(r'\d+')

def add_tuples(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> Tuple[int, int, int]:
  return tuple(map(sum, zip(a, b)))

cubes: Set[Tuple[int, int, int]] = set()
count = 0

directions: List[Tuple[int, int, int]] = [
  (1, 0, 0),
  (0, 1, 0),
  (0, 0, 1),
  (-1, 0, 0),
  (0, -1, 0),
  (0, 0, -1),
]

for line in open(0):
  cube = tuple(map(int, NUMBER.findall(line)))
  if cube in cubes:
    continue
  count += 6
  for direction in directions:
    if add_tuples(cube, direction) in cubes:
      count -= 2
  cubes.add(cube)

print(count)
