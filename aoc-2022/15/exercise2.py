import re

NUMBER = re.compile(r'[-\d]+')
MAX_POS = 4000000

class Diamond:
  def __init__(self, min_x, max_x, min_y, max_y):
    self.min_x = min_x
    self.max_x = max_x
    self.min_y = min_y
    self.max_y = max_y

  def intersect(self, other):
    return not (
      other.min_x > self.max_x or
      other.max_x < self.min_x or
      other.min_y > self.max_y or
      other.max_y < self.min_y
    )

  def is_valid(self):
    return \
      self.min_x <= self.max_x and \
      self.min_y <= self.max_y

  def split(self, cutter):
    if not self.intersect(cutter):
      return (self,)

    diamonds = (
      Diamond(cutter.max_x + 1, self.max_x,       self.min_y,       self.max_y),
      Diamond(self.min_x,       cutter.min_x - 1, self.min_y,       self.max_y),
      Diamond(self.min_x,       self.max_x,       cutter.max_y + 1, self.max_y),
      Diamond(self.min_x,       self.max_x,       self.min_y,       cutter.min_y - 1),
    )

    return filter(lambda d: d.is_valid(), diamonds)

  def is_single_point(self):
    return self.min_x == self.max_x and self.min_y == self.max_y

  def __hash__(self):
    return hash((self.min_x, self.max_x, self.min_y, self.max_y))

  def __eq__(self, other):
    return \
      self.min_x == other.min_x and \
      self.max_x == other.max_x and \
      self.min_y == other.min_y and \
      self.max_y == other.max_y

def manhattan_distance(p1, p2):
  return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

if __name__ == '__main__':
  diamonds = set()
  for line in open(0):
    x1, y1, x2, y2 = map(int, NUMBER.findall(line))
    radius = manhattan_distance((x1, y1), (x2, y2))
    diamonds.add(Diamond(
      x1 + y1 - radius,
      x1 + y1 + radius,
      MAX_POS - x1 + y1 - radius,
      MAX_POS - x1 + y1 + radius,
    ))

  areas = set([Diamond(0, 2 * MAX_POS, 0, 2 * MAX_POS)])
  for diamond in diamonds:
    new_areas = set()
    for area in areas:
      results = area.split(diamond)
      new_areas.update(results)
    areas = new_areas

  candidate = next(filter(lambda x:x.is_single_point(), areas))
  y = (candidate.min_x + candidate.min_y - MAX_POS) // 2
  x = candidate.min_x - y
  print(x * MAX_POS + y)