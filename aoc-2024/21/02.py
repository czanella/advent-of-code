from itertools import chain, pairwise

class Vector(tuple):
  def __add__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only add a Vector to another Vector')
    return Vector(a + b for (a, b) in zip(self, other))

  def __sub__(self, other):
    if not isinstance(other, Vector):
      raise ValueError('Can only subtract a Vector from another Vector')
    return Vector(a - b for (a, b) in zip(self, other))

numerical_keyboard = {
  '7': Vector((0,0)),
  '8': Vector((1,0)),
  '9': Vector((2,0)),
  '4': Vector((0,1)),
  '5': Vector((1,1)),
  '6': Vector((2,1)),
  '1': Vector((0,2)),
  '2': Vector((1,2)),
  '3': Vector((2,2)),
  'GAP': Vector((0,3)),
  '0': Vector((1,3)),
  'A': Vector((2,3)),
}

UP = Vector((0,-1))
RIGHT = Vector((1,0))
DOWN = Vector((0,1))
LEFT = Vector((-1,0))

arrow_keyboard = {
  'GAP': Vector((0,0)),
  UP: Vector((1,0)),
  'A': Vector((2,0)),
  LEFT: Vector((0,1)),
  DOWN: Vector((1,1)),
  RIGHT: Vector((2,1)),
}

arrow_keyboard_str = {
  UP: '^',
  RIGHT: '>',
  DOWN: 'v',
  LEFT: '<',
  'A': 'A',
}

def memoize(f):
  cache = {}

  def inner(*args):
    key = tuple(args)
    if key not in cache:
      cache[key] = f(*args)
    return cache[key]

  return inner

def horizontal_vertical(source, destination):
  delta = destination - source
  horizontal = Vector((
    -1 if delta[0] < 0 else 1,
    0,
  ))
  vertical = Vector((
    0,
    -1 if delta[1] < 0 else 1,
  ))
  for _ in range(abs(delta[0])):
    yield horizontal
  for _ in range(abs(delta[1])):
    yield vertical


def vertical_horizontal(source, destination):
  delta = destination - source
  horizontal = Vector((
    -1 if delta[0] < 0 else 1,
    0,
  ))
  vertical = Vector((
    0,
    -1 if delta[1] < 0 else 1,
  ))
  for _ in range(abs(delta[1])):
    yield vertical
  for _ in range(abs(delta[0])):
    yield horizontal

@memoize
def push_button(source, destination, gap, depth=0):
  if depth == 0:
    return 1
  candidates = []
  if gap != Vector((destination[0], source[1])):
    result = 0
    commands = map(
      lambda c:arrow_keyboard[c],
      chain(
        'A',
        horizontal_vertical(source, destination),
        'A',
      ),
    )
    for (s, d) in pairwise(commands):
      result += push_button(s, d, arrow_keyboard['GAP'], depth - 1)
    candidates.append(result)

  if gap != Vector((source[0], destination[1])):
    result = 0
    commands = map(
      lambda c:arrow_keyboard[c],
      chain(
        'A',
        vertical_horizontal(source, destination),
        'A',
      ),
    )
    for (s, d) in pairwise(commands):
      result += push_button(s, d, arrow_keyboard['GAP'], depth - 1)
    candidates.append(result)

  return min(candidates)

def push_sequence(sequence, depth=0):
  return sum(
    push_button(
      numerical_keyboard[a],
      numerical_keyboard[b],
      numerical_keyboard['GAP'],
      depth,
    ) for (a, b) in pairwise(chain('A', sequence))
  )

print(
  sum(
    push_sequence(row.strip(), 26) * int(row[:3]) for row in open('./input.txt')
  )
)
