from typing import List, Tuple, Set

class Position:
  def __init__(self, x: int, y: int):
    self.x = x
    self.y = y

  def __add__(self, other: "Position"):
    return Position(self.x + other.x, self.y + other.y)

  def __eq__(self, other: object):
    if not isinstance(other, Position):
      return NotImplemented
    return self.x == other.x and self.y == other.y

  def __hash__(self):
    return hash((self.x, self.y))


class Rock:
  def __init__(self, position: Position, *stone_positions: Tuple[int, int]):
    self.position = position
    self.stone_positions = set(map(lambda s:Position(*s), stone_positions))

  def stones(self):
    for stone_position in self.stone_positions:
      yield stone_position + self.position


class Pit:
  def __init__(self, width: int):
    self.width = width
    self.rock_height = 0
    self.space: Set[Position] = set()

  def test_rock(self, rock: Rock, delta: Position = Position(0,0)):
    for stone in rock.stones():
      test_stone = stone + delta
      if test_stone.x < 0 or \
        test_stone.x >= self.width or \
        test_stone.y <= 0 or \
        test_stone in self.space:
        return False

    return True

  def settle_rock(self, rock: Rock):
    new_stones = set(rock.stones())
    self.rock_height = max(self.rock_height, *(s.y for s in new_stones))
    self.space |= new_stones

  def has_line(self, y: int):
    return all((Position(x, y) in self.space) for x in range(self.width))

  def crop(self):
    queue: List[Position] = [Position(0, self.rock_height + 1)]
    visited: Set[Position] = set()
    new_space: Set[Position] = set()
    directions = [
      Position(-1, 0),
      Position(1, 0),
      Position(0, -1),
      Position(0, 1),
    ]

    while queue:
      current = queue[0]
      queue = queue[1:]
      for direction in directions:
        next = current + direction
        if next.x < 0 or \
          next.x >= self.width or \
          next.y > self.rock_height + 1 or \
          next.y <= 0 or \
          next in visited:
          continue
        if next in self.space:
          new_space.add(next)
        else:
          queue.append(next)
      visited.add(current)

    self.space = new_space

  def print(self, rock: Rock | None = None):
    rock_positions = set(rock.stones() if rock is not None else[])
    for y in range(max([self.rock_height, *(r.y for r in rock_positions)]), 0, -1):
      for x in range(self.width):
        p = Position(x, y)
        char = '.'
        if p in rock_positions:
          char = '@'
        elif p in self.space:
          char = '#'
        print(char, end = '')
      print()

directions = {
  '>': Position(1,0),
  '<': Position(-1,0),
}

wind: List[Position] = []

for line in open(0):
  for char in line.strip():
    wind.append(directions[char])

rock_models: List[List[Tuple[int, int]]] = [
  [(0, 0), (1, 0), (2, 0), (3, 0)],
  [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
  [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
  [(0, 0), (0, 1), (0, 2), (0, 3)],
  [(0, 0), (1, 0), (0, 1), (1, 1)],
]

pit = Pit(7)
rock_index = 0
wind_index = 0
gravity = Position(0, -1)

i = 0
result = 0
while i < 2022:
  rock = Rock(Position(2, pit.rock_height + 3 + 1), *rock_models[rock_index])
  can_fall = True
  while can_fall:
    if pit.test_rock(rock, wind[wind_index]):
      rock.position += wind[wind_index]
    wind_index = (wind_index + 1) % len(wind)
    can_fall = pit.test_rock(rock, gravity)
    if can_fall:
      rock.position += gravity
  pit.settle_rock(rock)
  result = pit.rock_height
  rock_index = (rock_index + 1) % len(rock_models)
  if rock_index == 0 and wind_index == 0:
    print(f'i: {i}')
    print(f'pit height: {pit.rock_height}')
    print(f'Has lid? {pit.has_line(pit.rock_height)}')
  i += 1
  if len(pit.space) > 1000:
    pit.crop()

print(result)
