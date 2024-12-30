import re

class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add Vector to another Vector')
    return Vector(a + b for (a, b) in zip(self, other))

def print_grid(walls, size):
  grid = [['.'] * size for _ in range(size)]
  for x, y in walls:
    grid[y][x] = '#'
  return '\n'.join(''.join(row) for row in grid)

UP = Vector((0, -1))
RIGHT = Vector((1, 0))
DOWN = Vector((0, 1))
LEFT = Vector((-1, 0))
DIRECTIONS = [
  UP,
  RIGHT,
  DOWN,
  LEFT,
]

def neighbors(pos, walls, size):
  for direction in DIRECTIONS:
    neighbor = pos + direction
    if neighbor in walls:
      continue
    if neighbor[0] < 0 or neighbor[0] >= size or neighbor[1] < 0 or neighbor[1] >= size:
      continue
    yield neighbor

def shortest_path(walls, size):
  pos = Vector((0, 0))
  finish = Vector((size - 1, size - 1))
  queue = [(pos, 0)]
  visited = set()
  while queue:
    current, dist_to_current = queue.pop(0)
    if current in visited:
      continue
    if current == finish:
      return dist_to_current
    visited.add(current)
    for neighbor in neighbors(current, walls, size):
      queue.append((neighbor, dist_to_current + 1))

  return None

GRID_SIZE = 71

walls = set()
input = open('./input.txt')
for _ in range(1024):
  walls.add(tuple(map(int, re.findall(r'\d+', input.readline()))))

result = None
for i, row in enumerate(input.readlines()):
  candidate = tuple(map(int, re.findall(r'\d+', row)))
  walls.add(candidate)
  if not shortest_path(walls, GRID_SIZE):
    result = candidate
    break

input.close()

if result:
  print('DONE!', result)
else:
  print('Couldn\'t find the solution')
