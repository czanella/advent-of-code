import re
from collections import defaultdict
from itertools import pairwise

HEX = {
  '0': 0,
  '1': 1,
  '2': 2,
  '3': 3,
  '4': 4,
  '5': 5,
  '6': 6,
  '7': 7,
  '8': 8,
  '9': 9,
  'a': 10,
  'b': 11,
  'c': 12,
  'd': 13,
  'e': 14,
  'f': 15,
}

def hex_to_dec(digits):
  result = 0
  for digit in digits:
    result = 16 * result + HEX[digit]
  return result

class Vector(tuple):
  def __add__(self, other):
    return Vector(map(sum, zip(self, other)))

  def __mul__(self, other):
    if not isinstance(other, int):
      raise ValueError('Can only multiply by int')
    return Vector(map(lambda x: x * other, self))

  def __rmul__(self, other):
    return self.__mul__(other)

RIGHT = Vector((0, 1))
DOWN = Vector((1, 0))
LEFT = Vector((0, -1))
UP = Vector((-1, 0))

DIRECTIONS = [
  RIGHT,
  DOWN,
  LEFT,
  UP,
]

DIRECTION_LETTERS = {
  'R': 0,
  'D': 1,
  'L': 2,
  'U': 3,
}

events_dict = defaultdict(lambda:{'start':set(), 'end':set()})

pos = Vector((0,0))
for row in map(lambda r:r.strip(), open('./sample.txt')):
  # *digits, direction = re.search(r'#(\w+)\)', row).group(1)
  # direction = DIRECTIONS[int(direction)]
  # distance = hex_to_dec(digits)
  direction, distance, _ = row.split(' ')
  direction = DIRECTIONS[DIRECTION_LETTERS[direction]]
  distance = int(distance)
  if direction == DOWN:
    events_dict[pos[0]]['start'].add(pos[1])
    pos += distance * direction
    events_dict[pos[0]]['end'].add(pos[1])
  elif direction == UP:
    events_dict[pos[0]]['end'].add(pos[1])
    pos += distance * direction
    events_dict[pos[0]]['start'].add(pos[1])
  else:
    pos += distance * direction

scanline = sorted(events_dict.items())
intermediate_pixels = 0
previous_y = -1
columns = set()
result = 0

for y, events in scanline:
  result += intermediate_pixels * (y - previous_y - 1)
  for x in events['start']:
    columns.add(x)
  sorted_columns = sorted(columns)
  inside = False
  for column in sorted_columns:
    if not inside:
      inside = True
    

print(result)