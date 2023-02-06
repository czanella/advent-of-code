import re
from itertools import product
from enum import Enum
from typing import Dict, Tuple, Callable, List

# Resources
NUMBER = re.compile(r'\d+')

class Mineral(Enum):
  ORE = 'ORE'
  CLAY = 'CLAY'
  OBSIDIAN = 'OBSIDIAN'
  GEODE = 'GEODE'

class ArithmeticDict(Dict[str, int]):
  def combine(self, other: "ArithmeticDict", cb: Callable[[int, int], int]):
    result = ArithmeticDict()
    for key in {*self.keys()} | {*other.keys()}:
      result[key] = cb(self[key], other[key])
    return result

  def compare(self, other: "ArithmeticDict", cb: Callable[[int, int], bool]):
    return all(cb(self[key], other[key]) for key in {*self.keys()} | {*other.keys()})

  def __getitem__(self, __key: str):
    return self.get(__key, 0)

  def __add__(self, other: "ArithmeticDict"):
    return self.combine(other, lambda a,b: a + b)

  def __sub__(self, other: "ArithmeticDict"):
    return self.combine(other, lambda a,b: a - b)

  def __gt__(self, other: "ArithmeticDict"):
    return self.compare(other, lambda a, b: a > b)

  def __ge__(self, other: "ArithmeticDict"):
    return self.compare(other, lambda a, b: a >= b)

  def __lt__(self, other: "ArithmeticDict"):
    return self.compare(other, lambda a, b: a < b)

  def __le__(self, other: "ArithmeticDict"):
    return self.compare(other, lambda a, b: a <= b)

  def __mul__(self, other: "ArithmeticDict | int"):
    if isinstance(other, int):
      return ArithmeticDict(**{k: v * other for (k, v) in self.items()})
    return self.combine(other, lambda a,b: a * b)

  def __rmul__(self, other: "ArithmeticDict | int"):
    return self.__mul__(other)
    
def count_possible_robots(resources: ArithmeticDict, robot_blueprint: ArithmeticDict):
  return min(resources[key] // robot_blueprint[key] for key in robot_blueprint.keys())


class State:
  def __init__(
    self,
    blueprint: Dict[Mineral, ArithmeticDict],
    robot_count: ArithmeticDict,
    resources: ArithmeticDict,
    remaining_time: int,
  ):
    self.blueprint = blueprint
    self.robot_count = robot_count
    self.resources = resources
    self.remaining_time = remaining_time

  def branch(self):
    results: List[State] = []

    for new_robot_count in (ArithmeticDict(
      ORE = ore,
      CLAY = clay,
      OBSIDIAN = obsidian,
      GEODE = geode,
    ) for (ore, clay, obsidian, geode) in product(
      range(count_possible_robots(self.resources, self.blueprint[Mineral.ORE]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.CLAY]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.OBSIDIAN]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.GEODE]) + 1),
    )):
      pass


# Solution
if __name__ == '__main__':
  def parse_blueprint(line: str) -> Tuple[int, Dict[Mineral, ArithmeticDict]]:
    values = NUMBER.findall(line)
    return (
      values[0],
      {
        Mineral.ORE: ArithmeticDict(ORE = values[1]),
        Mineral.CLAY: ArithmeticDict(ORE = values[2]),
        Mineral.OBSIDIAN: ArithmeticDict(ORE = values[3], CLAY = values[4]),
        Mineral.GEODE: ArithmeticDict(ORE = values[5], OBSIDIAN = values[6]),
      },
    )

  blueprints = [parse_blueprint(line) for line in open(0)]