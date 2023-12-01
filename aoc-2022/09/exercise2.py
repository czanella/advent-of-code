class RopeKnot:
  def __init__(self, x = 0, y = 0):
      self.x = x
      self.y = y

  def delta(self, other):
    return (
      self.x - other.x,
      self.y - other.y,
    )

  def move(self, x, y):
    self.x += x
    self.y += y

  def move_towards(self, other):
    dx, dy = other.delta(self)
    while abs(dx) > 1 or abs(dy) > 1:
      if dx != 0:
        self.x += 1 if dx > 0 else -1
      if dy != 0:
        self.y += 1 if dy > 0 else -1
      dx, dy = other.delta(self)

  def current_position(self):
    return (self.x, self.y)

if __name__ == '__main__':
  rope = [RopeKnot() for _ in range(10)]
  head = rope[0]
  tail = rope[-1]
  visited_positions = set()
  visited_positions.add(tail.current_position())

  directions = {
    'R': (1, 0),
    'U': (0, 1),
    'L': (-1, 0),
    'D': (0, -1)
  }

  for line in open(0):
    direction, steps = line.strip().split(' ')
    for step_count in range(int(steps)):
      head.move(*directions[direction])
      for knot_index in range(1, len(rope)):
        rope[knot_index].move_towards(rope[knot_index - 1])
      visited_positions.add(tail.current_position())

  print(len(visited_positions))
