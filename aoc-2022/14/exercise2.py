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
  result = set()
  for p1, p2 in pairwise(
    map(
      lambda token: tuple(map(int, token.split(','))),
      row.strip().split(' -> '),
    ),
  ):
    result.update(generate_line(p1, p2))

  return result

def next_positions(sand):
  y = sand[1] + 1
  yield (sand[0], y)
  yield (sand[0] - 1, y)
  yield (sand[0] + 1, y)
  yield None

def add_sand(cave, start_position, max_y):
  sand = start_position
  while next_position := next(
    filter(
      lambda p: p == None or (p not in cave and p[1] < max_y),
      next_positions(sand),
    )
  ):
    sand = next_position

  return sand

cave = set()
for line in open(0):
  cave |= parse_row(line)

initial_position = (500, 0)
max_y = max(rock[1] for rock in cave) + 2
count = 1

while (sand := add_sand(cave, initial_position, max_y)) != initial_position:
  cave.add(sand)
  count += 1

print(count)