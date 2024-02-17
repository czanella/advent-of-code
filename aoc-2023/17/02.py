import sys
from heapq import heappop, heappush

MIN_STEPS = 4
MAX_STEPS = 10


def same_class(f):
  def inner(self, other):
    if self.__class__ != other.__class__:
      raise ValueError(f'Can\'t compare {self} with {other}')
    return f(self, other)
  return inner


class Node:
  def __init__(self, id):
    self.id = id
    self.neighbors = {}
    self.is_final = False

  def __str__(self):
    return self.id

class Path:
  def __init__(self, node, distance, previous=None):
    self.node = node
    self.previous = previous
    self.distance = distance

  @same_class
  def __lt__(self, other):
    return self.distance < other.distance

  @same_class
  def __le__(self, other):
    return self.distance <= other.distance

  @same_class
  def __gt__(self, other):
    return self.distance > other.distance

  @same_class
  def __ge__(self, other):
    return self.distance >= other.distance

  @same_class
  def __eq__(self, other):
    return self.distance == other.distance


def build_graph(input):
  horizontal_nodes = list(
    map(
      lambda row: list(map(
        lambda column:Node(f'H {row[0]}|{column[0]}'),
        enumerate(row[1]),
      )),
      enumerate(input),
    )
  )

  vertical_nodes = list(
    map(
      lambda row: list(map(
        lambda column:Node(f'V {row[0]}|{column[0]}'),
        enumerate(row[1]),
      )),
      enumerate(input),
    )
  )

  for i in range(len(input)):
    for j in range(len(input[i])):
      cost = 0
      for k in range(j + 1, min(j + MAX_STEPS + 1, len(input[i]))):
        cost += input[i][k]
        if k - j >= MIN_STEPS:
          horizontal_nodes[i][j].neighbors[vertical_nodes[i][k]] = cost

      cost = 0
      for k in range(j - 1, max(j - MAX_STEPS - 1, -1), -1):
        cost += input[i][k]
        if j - k >= MIN_STEPS:
          horizontal_nodes[i][j].neighbors[vertical_nodes[i][k]] = cost

      cost = 0
      for k in range(i + 1, min(i + MAX_STEPS + 1, len(input))):
        cost += input[k][j]
        if k - i >= MIN_STEPS:
          vertical_nodes[i][j].neighbors[horizontal_nodes[k][j]] = cost

      cost = 0
      for k in range(i - 1, max(i - MAX_STEPS - 1, -1), -1):
        cost += input[k][j]
        if i - k >= MIN_STEPS:
          vertical_nodes[i][j].neighbors[horizontal_nodes[k][j]] = cost

  horizontal_nodes[-1][-1].is_final = True
  vertical_nodes[-1][-1].is_final = True

  return (
    horizontal_nodes[0][0],
    vertical_nodes[0][0],
  )

def shortest_path(initial_nodes):
  paths = list(map(lambda node:Path(node, 0), initial_nodes))
  visited = set()

  while len(paths) > 0:
    candidate = heappop(paths)
    if candidate.node.is_final:
      return candidate

    if candidate.node in visited:
      continue

    visited.add(candidate.node)
    for neighbor, distance in candidate.node.neighbors.items():
      if neighbor not in visited:
        heappush(
          paths,
          Path(neighbor, distance + candidate.distance, candidate),
        )

  return None

input = list(
  map(
    lambda row:list(map(int, row.strip())),
    sys.stdin,
  ),
)

initial_nodes = build_graph(input)
result = shortest_path(initial_nodes)
print(result.distance)
