from typing import List, Tuple, Set

NUMBER_OF_ROCKS = 1000000000000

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

cycle: List[Tuple[Tuple[int, int], int]] = []
cycle_set: Set[Tuple[int, int]] = set()

result = 0
while True:
  cycle_step = (wind_index, rock_index)
  if rock_index == 0 and cycle_step in cycle_set:
    cycle_start_index, _ = next(
      filter(
        lambda x: x[1][0] == cycle_step,
        enumerate(cycle)
      )
    )
    cycle_size = len(cycle) - cycle_start_index
    height_start = cycle[cycle_start_index][1]
    height_per_cycle = pit.rock_height - height_start
    number_of_full_cycles = (NUMBER_OF_ROCKS - cycle_start_index) // cycle_size
    cycle_end_index = (NUMBER_OF_ROCKS - cycle_start_index) % cycle_size + cycle_start_index
    result = height_per_cycle * number_of_full_cycles + cycle[cycle_end_index][1]
    break
  else:
    cycle.append((cycle_step, pit.rock_height))
    cycle_set.add(cycle_step)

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

print(result)
