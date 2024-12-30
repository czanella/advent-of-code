from collections import defaultdict

class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add Vector to other Vectors')
    return Vector(a + b for (a, b) in zip(self, other))

UP = Vector((0, -1))
DOWN = Vector((0, 1))
LEFT = Vector((-1, 0))
RIGHT = Vector((1, 0))

DIRECTIONS = (
  UP,
  DOWN,
  LEFT,
  RIGHT,
)

def neighbors(pos, walls):
  for direction in DIRECTIONS:
    neighbor = pos + direction
    if neighbor not in walls:
      yield neighbor

def get_cheats(walls, distance_to_end):
  for wall in walls:
    wall_neighbors = list(
      filter(
        lambda n:n in distance_to_end,
        neighbors(wall, walls)
      ),
    )
    if len(wall_neighbors) < 2:
      continue
    min_neighbor = min(distance_to_end[n] for n in wall_neighbors)
    max_neighbor = max(distance_to_end[n] for n in wall_neighbors)
    yield wall, max_neighbor - min_neighbor - 2

walls = set()
start = None
end = None

for i, row in enumerate(open('./input.txt')):
  for j, letter in enumerate(row.strip()):
    if letter == '#':
      walls.add(Vector((j, i)))
    elif letter == 'S':
      start = Vector((j, i))
    elif letter == 'E':
      end = Vector((j, i))

distance_to_end = {}
queue = [(end, 0)]
while queue:
  current, distance_to_current = queue.pop(0)
  if current in distance_to_end:
    continue
  distance_to_end[current] = distance_to_current
  for neighbor in neighbors(current, walls):
    queue.append((neighbor, distance_to_current + 1))

result = 0
for position, save in filter(lambda c:c[1] >= 100, get_cheats(walls, distance_to_end)):
  result += 1

print(result)