class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add Vector to other vectors')
    return Vector(map(sum, zip(self, other)))

  def __mul__(self, other):
    if not isinstance(other, int):
      raise ValueError('Can only multiply Vector by an int')
    return Vector(map(lambda x:x*other, self))

  def __rmul__(self, other):
    return self.__mul__(other)

def draw_grid(width, height, walls, boxes, pos):
  grid = [['.'] * width for _ in range(height)]
  for wall in walls:
    grid[wall[1]][wall[0]] = '#'
  for box in boxes:
    grid[box[1]][box[0]] = '['
    grid[box[1]][box[0] + 1] = ']'
  grid[pos[1]][pos[0]] = '@'

  return '\n'.join(''.join(row) for row in grid)

UP = Vector((0, -1))
DOWN = Vector((0, 1))
RIGHT = Vector((1, 0))
LEFT = Vector((-1, 0))

DIRECTIONS = {
  '^': UP,
  'v': DOWN,
  '>': RIGHT,
  '<': LEFT,
}

walls = set()
boxes = set()
pos = None
moves = []
width = 0
height = 0

parsing_map = True
for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  if not row:
    parsing_map = False
  elif parsing_map:
    height = max(height, i + 1)
    for j, letter in enumerate(row):
      width = max(width, j + 1)
      if letter == '#':
        walls.add(Vector((2 * j, i)))
        walls.add(Vector((2 * j + 1, i)))
      elif letter == 'O':
        boxes.add(Vector((2 * j, i)))
      elif letter == '@':
        pos = Vector((2 * j, i))
  else:
    for letter in row.strip():
      if letter in DIRECTIONS:
        moves.append(DIRECTIONS[letter])

width *= 2

for move in moves:
  boxes_to_move = set()
  if move == LEFT or move == RIGHT:
    i = 2 if move == LEFT else 1
    while (cursor := pos + i * move) in boxes:
      boxes_to_move.add(cursor)
      i += 2
  else:
    queue = [pos]
    while queue:
      current = queue.pop(0)
      if (current + move) in boxes:
        queue.append(current + move)
        queue.append(current + move + RIGHT)
        boxes_to_move.add(current + move)
      elif (current + move + LEFT) in boxes:
        queue.append(current + move + LEFT)
        queue.append(current + move)
        boxes_to_move.add(current + move + LEFT)

  needed_spaces = set()
  if move == LEFT:
    needed_spaces = set(box + LEFT for box in boxes_to_move)
  elif move == RIGHT:
    needed_spaces = set(box + 2 * RIGHT for box in boxes_to_move)
  else:
    needed_spaces = set(box + move for box in boxes_to_move) | set(box + move + RIGHT for box in boxes_to_move)

  if not (needed_spaces & walls):
    for box in boxes_to_move:
      boxes.remove(box)
    for box in boxes_to_move:
      boxes.add(box + move)
    if pos + move not in walls:
      pos += move

print(sum(box[0] + 100 * box[1] for box in boxes))
