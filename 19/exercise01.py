import re
from itertools import product
from typing import Dict, Tuple, Callable, List

# Resources
NUMBER = re.compile(r'\d+')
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
    blueprint: Dict[str, ArithmeticDict],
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
    zero = ArithmeticDict()

    for new_robot_count in (ArithmeticDict(
      ORE = ore,
      CLAY = clay,
      OBSIDIAN = obsidian,
      GEODE = geode,
    ) for (ore, clay, obsidian, geode) in product(
      range(count_possible_robots(self.resources, self.blueprint[ORE]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[CLAY]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[OBSIDIAN]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[GEODE]) + 1),
    )):
      new_resources = self.resources - (
        new_robot_count[ORE] * self.blueprint[ORE] +
        new_robot_count[CLAY] * self.blueprint[CLAY] +
        new_robot_count[OBSIDIAN] * self.blueprint[OBSIDIAN] +
        new_robot_count[GEODE] * self.blueprint[GEODE]
      )
      if new_resources >= zero:
        results.append(
          State(
            blueprint= self.blueprint,
            resources= new_resources + self.robot_count,
            robot_count= self.robot_count + new_robot_count,
            remaining_time= self.remaining_time - 1,
          )
        )

    return results

# Solution
def parse_blueprint(line: str) -> Tuple[int, Dict[str, ArithmeticDict]]:
  values = list(map(int, NUMBER.findall(line)))
  return (
    values[0],
    {
      ORE: ArithmeticDict(ORE= values[1]),
      CLAY: ArithmeticDict(ORE= values[2]),
      OBSIDIAN: ArithmeticDict(ORE= values[3], CLAY= values[4]),
      GEODE: ArithmeticDict(ORE= values[5], OBSIDIAN= values[6]),
    },
  )

def solve_blueprint(blueprint: Dict[str, ArithmeticDict]):
  best_geode: int = 0

  states = [
    State(
      blueprint= blueprint,
      remaining_time= 24,
      resources=ArithmeticDict(),
      robot_count= ArithmeticDict(ORE= 1),
    ),
  ]

  while states:
    state = states.pop()
    print(f'Time: {state.remaining_time} - States: {len(states) + 1} - Best: {best_geode}')
    new_states = state.branch()
    ongoing_states = list(filter(lambda s: s.remaining_time > 0, new_states))
    end_states = list(filter(lambda s: s.remaining_time <= 0, new_states))

    if end_states:
      best_geode = max(best_geode, *map(lambda s: s.resources[GEODE], end_states))

    states += ongoing_states

  return best_geode

if __name__ == '__main__':
  blueprints = [parse_blueprint(line) for line in open(0)]
  print(solve_blueprint(blueprints[0][1]))
