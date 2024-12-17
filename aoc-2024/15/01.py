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


DIRECTIONS = {
  '^': Vector((0, -1)),
  'v': Vector((0, 1)),
  '>': Vector((1, 0)),
  '<': Vector((-1, 0)),
}

walls = set()
boxes = set()
pos = None
moves = []

parsing_map = True
for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  if not row:
    parsing_map = False
  elif parsing_map:
    for j, letter in enumerate(row):
      if letter == '#':
        walls.add(Vector((j, i)))
      elif letter == 'O':
        boxes.add(Vector((j, i)))
      elif letter == '@':
        pos = Vector((j, i))
  else:
    for letter in row.strip():
      if letter in DIRECTIONS:
        moves.append(DIRECTIONS[letter])

for move in moves:
  i = 1
  while (candidate := pos + i * move) not in walls:
    if candidate not in boxes:
      if i > 1:
        boxes.add(candidate)
        boxes.remove(pos + move)
      pos = pos + move
      break
    else:
      i += 1

print(
  sum(
    map(
      lambda b:b[0] + 100 * b[1],
      boxes,
    ),
  ),
)
