import heapq

class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add a Vector to another Vector')
    return Vector(a + b for (a, b) in zip(self, other))

RIGHT = Vector((1, 0))
UP = Vector((0, -1))
LEFT = Vector((-1, 0))
DOWN = Vector((0, 1))

ROTATIONS = {
  RIGHT: (UP, DOWN),
  UP: (LEFT, RIGHT),
  LEFT: (UP, DOWN),
  DOWN: (LEFT, RIGHT),
}

def neighbors(state):
  pos, direction = state
  yield (pos + direction, direction)
  for rotation in ROTATIONS[direction]:
    yield(pos, rotation)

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

queue = [(0, (start, RIGHT))]
visited = {}

while queue:
  cost, current = heapq.heappop(queue)
  if current in visited:
    continue
  visited[current] = cost
  if current[0] == end:
    print(cost)
    break

  for neighbor in neighbors(current):
    if neighbor in visited or neighbor[0] in walls:
      continue
    heapq.heappush(
      queue,
      (
        cost + (1 if neighbor[1] == current[1] else 1000),
        neighbor,
      ),
    )
