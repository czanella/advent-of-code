class Vector(tuple):
  def __add__(self, other):
    return Vector(map(sum, zip(self, other)))


UP = Vector((-1, 0))
RIGHT = Vector((0, 1))
DOWN = Vector((1, 0))
LEFT = Vector((0, -1))

DIRECTIONS = [
  UP,
  RIGHT,
  DOWN,
  LEFT,
]

obstacles = set()
pos = Vector((-1, -1))
width = -1
height = -1
for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  width = max(width, len(row))
  height = max(height, i + 1)
  for j, letter in enumerate(row):
    if letter == '#':
      obstacles.add(Vector((i, j)))
    elif letter == '^':
      pos = Vector((i, j))

visited = set([pos])
direction = 0
while pos[0] >=0 and pos[0] < height and pos[1] >= 0 and pos[1] < width:
  while pos + DIRECTIONS[direction] in obstacles:
    direction = (direction + 1) % len(DIRECTIONS)
  pos += DIRECTIONS[direction]
  visited.add(pos)

print(len(visited) - 1)
