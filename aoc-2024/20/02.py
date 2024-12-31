class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add Vector to other Vectors')
    return Vector(a + b for (a, b) in zip(self, other))

  def __mul__(self, other):
    if not isinstance(other, int):
      raise ValueError('Can only add Vector by ints')
    return Vector(other * a for a in self)

  def __rmul__(self, other):
    return self.__mul__(other)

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

def manhattan_distance(radius):
  for x in range(-radius, radius + 1):
    d = abs(x)
    for y in range(-(radius - d), radius - d + 1):
      yield Vector((x, y))

def get_cheats(distance_to_end, radius):
  manhattan_mask = tuple(manhattan_distance(radius))
  for source, source_distance in distance_to_end.items():
    for x in manhattan_mask:
      destination = source + x
      if destination not in distance_to_end:
        continue
      destination_distance = distance_to_end[destination]
      yield destination_distance - source_distance - (abs(x[0]) + abs(x[1]))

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
for _ in filter(lambda c:c >= 100, get_cheats(distance_to_end, 20)):
  result += 1

print(result)