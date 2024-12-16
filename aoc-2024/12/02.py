from collections import defaultdict

class Vector(tuple):
  def __add__(self, other):
    return Vector(map(sum, zip(self, other)))

UP = Vector((-1, 0))
DOWN = Vector((1, 0))
LEFT = Vector((0, -1))
RIGHT = Vector((0, 1))

DIRECTIONS = (
  UP,
  DOWN,
  LEFT,
  RIGHT,
)

def paint(garden, pos, visited):
  area = 0
  perimeter = 0
  perimeter_set = defaultdict(set)
  letter = garden[pos]
  queue = [pos]

  while queue:
    current = queue.pop(0)
    if current in visited:
      continue
    visited.add(current)
    area += 1
    for direction in DIRECTIONS:
      neighbor = current + direction
      if neighbor not in garden or garden[neighbor] != letter:
        perimeter += 1
        perimeter_set[direction].add(current)
      else:
        queue.append(neighbor)

  for pos in perimeter_set[UP]:
    if pos + RIGHT in perimeter_set[UP]:
      perimeter -= 1

  for pos in perimeter_set[DOWN]:
    if pos + RIGHT in perimeter_set[DOWN]:
      perimeter -= 1

  for pos in perimeter_set[LEFT]:
    if pos + DOWN in perimeter_set[LEFT]:
      perimeter -= 1

  for pos in perimeter_set[RIGHT]:
    if pos + DOWN in perimeter_set[RIGHT]:
      perimeter -= 1

  return area * perimeter


garden = {}
width = 0
height = 0
for i, row in enumerate(open('./input.txt')):
  height = max(height, i)
  for j, letter in enumerate(row.strip()):
    width = max(width, j)
    garden[(i, j)] = letter

width += 1
height += 1

visited = set()
result = 0
for i in range(height):
  for j in range(width):
    pos = Vector((i, j))
    if pos not in visited:
      result += paint(garden, pos, visited)

print(result)
