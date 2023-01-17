from typing import List, Tuple, Set

def add_tuples(*tuples: Tuple[int, int]) -> Tuple[int, int]:
  return tuple(
    map(
      sum,
      zip(*tuples),
    ),
  )

class Rock:
  def __init__(self, *positions: tuple[int, int]):
    self.positions = set(positions)
    self.height = max(abs(p[1]) for p in self.positions) + 1

class Pit:
  def __init__(self, width: int):
    self.width = width
    self.rock_height = 0
    self.space: Set[Tuple[int, int]] = {(0, x) for x in range(self.width)}
    self.rock: Rock | None = None
    self.rock_position: Tuple[int, int] | None = None

  def add_rock(self, rock: Rock):
    self.rock = rock
    self.rock_position = (2, self.rock_height + 3 + rock.height)

  def move_rock(self, direction: Tuple[int, int]):
    if self.rock is None or self.rock_position is None:
      raise Exception('Must add a rock before trying to move it')

    for position in self.rock.positions:
      target_position = add_tuples(
        self.rock_position,
        direction,
        position,
      )
      if target_position[0] < 0 or target_position[0] >= self.width or target_position in self.space:
        return False

    self.rock_position = add_tuples(self.rock_position, direction)
    return True

  def settle_rock(self):
    if self.rock is None or self.rock_position is None:
      raise Exception('Must add a rock before trying to settle it')

    new_positions = {add_tuples(position, self.rock_position) for position in self.rock.positions}
    self.rock_height = max(self.rock_height, *(p[1] for p in new_positions))
    self.space |= new_positions
    self.rock = None
    self.rock_position = None

directions = {
  '>': (1,0),
  '<': (-1,0),
}

wind: List[Tuple[int, int]] = []

for line in open(0):
  for char in line.strip():
    wind.append(directions[char])

rocks = [
  Rock((0, 0), (0, 1), (0, 2), (0, 3)),
  Rock((0, 1), (1, 0), (1, 1), (1, 2), (2, 1)),
  Rock((0, 2), (1, 2), (2, 0), (2, 1), (2, 2)),
  Rock((0, 0), (1, 0), (2, 0), (3, 0)),
  Rock((0, 0), (0, 1), (1, 0), (1, 1)),
]

pit = Pit(7)
rock_index = 0
wind_index = 0

for _ in range(2022):
  pit.add_rock(rocks[rock_index])
  rock_index = (rock_index + 1) % len(rocks)
  can_fall = True
  while can_fall:
    pit.move_rock(wind[wind_index])
    wind_index = (wind_index + 1) % len(wind)
    can_fall = pit.move_rock((0, -1))
  pit.settle_rock()

print(pit.rock_height)