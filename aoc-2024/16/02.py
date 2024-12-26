import heapq
from collections import defaultdict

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

queue = [(0, (start, RIGHT), (start, RIGHT))]
visited = {}
backtrack = defaultdict(lambda:[])

while queue:
  cost, source, destination = heapq.heappop(queue)
  if destination not in visited:
    visited[destination] = cost

    for neighbor in neighbors(destination):
      if neighbor[0] not in walls:
        heapq.heappush(
          queue,
          (
            cost + (1 if neighbor[1] == destination[1] else 1000),
            destination,
            neighbor,
          ),
        )

  if visited[destination] == cost:
    backtrack[destination].append(source)

visited_positions = set()
visited_nodes = set()
end_positions = [
  (end, UP),
  (end, DOWN),
  (end, LEFT),
  (end, RIGHT),
]
best_cost = min(visited[p] for p in end_positions)
queue = list(filter(lambda x:visited[x] == best_cost, end_positions))

while queue:
  current = queue.pop(0)
  if current in visited_nodes:
    continue
  visited_positions.add(current[0])
  visited_nodes.add(current)
  for next in backtrack[current]:
    queue.append(next)

print(len(visited_positions))
