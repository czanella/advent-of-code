from itertools import pairwise

def generate_line(p1, p2):
  dx = p2[0] - p1[0]
  dy = p2[1] - p1[1]
  direction = (
    0 if dx == 0 else 1 if dx > 0 else -1,
    0 if dy == 0 else 1 if dy > 0 else -1,
  )
  cursor = p1
  yield cursor
  while cursor != p2:
    cursor = (
      cursor[0] + direction[0],
      cursor[1] + direction[1],
    )
    yield cursor

def parse_row(row):
  points = list(
    map(
      lambda token: tuple(map(int, token.split(','))),
      row.strip().split(' -> '),
    )
  )
  result = set()
  for p1, p2 in pairwise(points):
    for rock in generate_line(p1, p2):
      result.add(rock)

  return result

def add_sand(cave, start_position, max_y):
  sand = start_position
  while sand[1] <= max_y:
    next_positions = list(filter(lambda x: x not in cave, [
      (sand[0], sand[1] + 1),
      (sand[0] - 1, sand[1] + 1),
      (sand[0] + 1, sand[1] + 1),
    ]))
    if not next_positions:
      return sand
    sand = next_positions[0]

  return None

cave = set()
for line in open(0):
  cave |= parse_row(line)

max_y = max(rock[1] for rock in cave)
count = 0

while sand := add_sand(cave, (500, 0), max_y):
  cave.add(sand)
  count += 1

print(count)