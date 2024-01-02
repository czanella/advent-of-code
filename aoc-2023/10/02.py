import sys
from itertools import zip_longest


class Vector(list):
  def __add__(self, value):
    if value.__class__ != Vector and value.__class__ != list:
      raise NotImplementedError

    if len(self) != len(value):
      raise ValueError('Can\'t add Vectors with different lengths')

    return Vector(
      map(
        lambda x:x[0] + x[1],
        zip_longest(self, value),
      )
    )

  def __radd__(self, value):
    return self.__add__(value)

  def __mul__(self, value):
    if value.__class__ != int and value.__class__ != float:
      raise NotImplementedError

    return Vector(
      map(
        lambda x:x * value,
        self,
      )
    )

  def __rmul__(self, value):
    return self.__mul__(value)

  def __truediv__(self, value):
    if value.__class__ != int and value.__class__ != float:
      raise NotImplementedError

    return Vector(
      map(
        lambda x:x / value,
        self,
      )
    )

  def __floordiv__(self, value):
    if value.__class__ != int and value.__class__ != float:
      raise NotImplementedError

    return Vector(
      map(
        lambda x:x // value,
        self,
      )
    )

  def __neg__(self):
    return self.__mul__(-1)

  def __hash__(self):
    return hash(tuple(self))

UP = Vector([0, -1])
DOWN = Vector([0, 1])
LEFT = Vector([-1, 0])
RIGHT = Vector([1, 0])
DOWN_RIGHT = DOWN + RIGHT

PIPES = {
  '|': { UP, DOWN },
  '-': { LEFT, RIGHT },
  'L': { UP, RIGHT },
  'J': { UP, LEFT },
  '7': { DOWN, LEFT },
  'F': { DOWN, RIGHT },
  '.': set(),
  'S': { UP, DOWN, LEFT, RIGHT },
}

def get_pipe(pipe_map, pos):
  if pos[1] < 0 or \
    pos[1] >= len(pipe_map) or \
    pos[0] < 0 or \
    pos[0] >= len(pipe_map[0]):
    return '.'

  return pipe_map[pos[1]][pos[0]]

def find_loop(pipe_map):
  s_y, row_with_S = next(filter(lambda r:r[1].find('S') >= 0, enumerate(pipe_map)))
  s_x = row_with_S.find('S')
  initial_pos = Vector([s_x, s_y])

  for initial_direction in [UP, DOWN, LEFT, RIGHT]:
    direction = initial_direction
    pos = initial_pos + direction
    pipe = get_pipe(pipe_map, pos)
    if -direction not in PIPES[pipe]:
      continue
    visited = {pos}
    while pipe != '.' and pipe != 'S':
      next_direction = (PIPES[pipe] - {-direction}).pop()
      next_pos = pos + next_direction
      next_pipe = get_pipe(pipe_map, next_pos)
      if -direction not in PIPES[pipe]:
        next_pipe = '.'
      pipe = next_pipe
      pos = next_pos
      direction = next_direction
      visited.add(pos)

    if pipe == 'S':
      s_pipe_directions = { initial_direction, -next_direction }
      s_pipe = next(filter(lambda k: PIPES[k] == s_pipe_directions, PIPES.keys()))
      pipe_map[s_y] = pipe_map[s_y].replace('S', s_pipe)
      return (visited, s_pipe)

  return (None, None)

def flood_fill(pipe_image, width, height):
  painted_pipe = set()
  visited = set()
  queue = [Vector([0, 0])]
  while len(queue) > 0:
    pos, queue = queue[0], queue[1:]
    if pos in visited or pos in pipe_image:
      continue
    visited.add(pos)
    painted_pipe.add(pos // 3)
    for direction in [UP, DOWN, LEFT, RIGHT]:
      next_pos = pos + direction
      if next_pos[0] >= 0 and \
        next_pos[0] < width and \
        next_pos[1] >= 0 and \
        next_pos[1] < height and \
        next_pos not in visited and \
        next_pos not in pipe_image:
        queue.append(next_pos)

  return painted_pipe

pipe_map = list(map(lambda l:l.strip(), sys.stdin))
loop, _ = find_loop(pipe_map)
width = len(pipe_map[0])
height = len(pipe_map)

pipe_image = set()
for i, pipe_row in enumerate(pipe_map):
  for j, pipe in enumerate(pipe_row):
    pos = Vector([j, i])
    if pos in loop:
      center = 3 * pos + DOWN_RIGHT
      pipe_image.add(center)
      for direction in PIPES[pipe]:
        pipe_image.add(center + direction)

painted_pipe = flood_fill(pipe_image, 3 * width, 3 * height)
print(width * height - len(painted_pipe))