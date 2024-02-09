import sys
from collections import defaultdict

RIGHT = (0, 1)
UP = (-1, 0)
LEFT = (0, -1)
DOWN = (1, 0)

reflections = {
  (RIGHT, '.'): (RIGHT, ),
  (UP, '.'): (UP, ),
  (LEFT, '.'): (LEFT, ),
  (DOWN, '.'): (DOWN, ),

  (RIGHT, '/'): (UP, ),
  (UP, '/'): (RIGHT, ),
  (LEFT, '/'): (DOWN, ),
  (DOWN, '/'): (LEFT, ),

  (RIGHT, '\\'): (DOWN, ),
  (UP, '\\'): (LEFT, ),
  (LEFT, '\\'): (UP, ),
  (DOWN, '\\'): (RIGHT, ),

  (RIGHT, '|'): (UP, DOWN),
  (UP, '|'): (UP, ),
  (LEFT, '|'): (UP, DOWN),
  (DOWN, '|'): (DOWN, ),

  (RIGHT, '-'): (RIGHT, ),
  (UP, '-'): (LEFT, RIGHT),
  (LEFT, '-'): (LEFT, ),
  (DOWN, '-'): (LEFT, RIGHT),
}

mirrors = list(
  map(
    lambda x: x.strip(),
    sys.stdin,
  )
)

def compute_energy(mirrors, initial_pos, initial_direction):
  rays = [(initial_pos, initial_direction)]
  energized = defaultdict(set)

  while len(rays) > 0:
    next_rays = []
    for pos, direction in rays:
      energized[pos].add(direction)
      space = mirrors[pos[0]][pos[1]]
      for new_direction in reflections[(direction, space)]:
        new_pos = (
          pos[0] + new_direction[0],
          pos[1] + new_direction[1],
        )
        if new_pos[0] >= 0 and \
          new_pos[0] < len(mirrors) and \
          new_pos[1] >= 0 and \
          new_pos[1] < len(mirrors[0]) and \
          new_direction not in energized[new_pos]:
          next_rays.append((new_pos, new_direction))
    rays = next_rays

  return len(energized)

rays = [
  *[((0, x), DOWN) for x in range(len(mirrors[0]))],
  *[((len(mirrors) - 1, x), UP) for x in range(len(mirrors[0]))],
  *[((x, 0), RIGHT) for x in range(len(mirrors))],
  *[((len(mirrors[0]) - 1, x), RIGHT) for x in range(len(mirrors))],
]

print(
  max(
    map(
      lambda ray: compute_energy(mirrors, *ray),
      rays,
    ),
  ),
)
