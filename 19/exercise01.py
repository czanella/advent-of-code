import re
from itertools import product
from enum import Enum
from typing import Dict, Tuple

# Resources
NUMBER = re.compile(r'\d+')

class Mineral(Enum):
  ORE = 'ORE'
  CLAY = 'CLAY'
  OBSIDIAN = 'OBSIDIAN'
  GEODE = 'GEODE'

class MineralCount:
  def __init__(
    self,
    ORE: int = 0,
    CLAY: int = 0,
    OBSIDIAN: int = 0,
    GEODE: int = 0,
  ):
    self.ORE = ORE
    self.CLAY = CLAY
    self.OBSIDIAN = OBSIDIAN
    self.GEODE = GEODE

  def __add__(self, other: "MineralCount"):
    return MineralCount(
      ORE = self.ORE + other.ORE,
      CLAY = self.CLAY + other.CLAY,
      OBSIDIAN = self.OBSIDIAN + other.OBSIDIAN,
      GEODE = self.GEODE + other.GEODE,
    )

  def __sub__(self, other: "MineralCount"):
    return MineralCount(
      ORE = self.ORE - other.ORE,
      CLAY = self.CLAY - other.CLAY,
      OBSIDIAN = self.OBSIDIAN - other.OBSIDIAN,
      GEODE = self.GEODE - other.GEODE,
    )

  def __iter__(self):
    return iter([
      self.ORE,
      self.CLAY,
      self.OBSIDIAN,
      self.GEODE,
    ])


def count_possible_robots(resources: MineralCount, robot_blueprint: MineralCount):
  return min(r // b for (r, b) in zip(resources, robot_blueprint))


class State:
  def __init__(
    self,
    blueprint: Dict[Mineral, MineralCount],
    robot_count: MineralCount,
    resources: MineralCount,
    remaining_time: int,
  ):
    self.blueprint = blueprint
    self.robot_count = robot_count
    self.resources = resources
    self.remaining_time = remaining_time

  def branch(self):
    # 1: iterate through all possible robot count combinations
    for new_robot_count in ({
      Mineral.ORE: ore,
      Mineral.CLAY: clay,
      Mineral.OBSIDIAN: obsidian,
      Mineral.GEODE: geode,
    } for (ore, clay, obsidian, geode) in product(
      range(count_possible_robots(self.resources, self.blueprint[Mineral.ORE]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.CLAY]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.OBSIDIAN]) + 1),
      range(count_possible_robots(self.resources, self.blueprint[Mineral.GEODE]) + 1),
    )):
      pass


# Solution
def parse_blueprint(line: str) -> Tuple[int, Dict[Mineral, MineralCount]]:
  values = NUMBER.findall(line)
  return (
    values[0],
    {
      Mineral.ORE: MineralCount(ORE = values[1]),
      Mineral.CLAY: MineralCount(ORE = values[2]),
      Mineral.OBSIDIAN: MineralCount(ORE = values[3], CLAY = values[4]),
      Mineral.GEODE: MineralCount(ORE = values[5], OBSIDIAN = values[6]),
    },
  )

blueprints = [parse_blueprint(line) for line in open(0)]