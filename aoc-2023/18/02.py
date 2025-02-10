import re
from collections import defaultdict
from itertools import batched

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

def pixels_in_row(segments):
  return sum(p[1] - p[0] + 1 for p in batched(segments, 2))

def mix_segments(s1, s2):
  events = sorted(
    (x, 1 if i % 2 == 0 else -1) for i, x in enumerate(s1 + s2)
  )
  result = []
  count = 0
  for x, k in events:
    if count == 0:
      result.append(x)
    count += k
    if count == 0:
      result.append(x)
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

RIGHT = Vector((1, 0))
DOWN = Vector((0, 1))
LEFT = Vector((-1, 0))
UP = Vector((0, -1))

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

START = 'START'
END = 'END'
vertices = defaultdict(list)

pos = Vector((0,0))
for row in map(lambda r:r.strip(), open('./input.txt')):
  *digits, direction = re.search(r'#(\w+)\)', row).group(1)
  direction = DIRECTIONS[int(direction)]
  distance = hex_to_dec(digits)
  #direction, distance, _ = row.split(' ')
  #direction = DIRECTIONS[DIRECTION_LETTERS[direction]]
  #distance = int(distance)
  next_pos = pos + distance * direction

  if direction == UP:
    vertices[next_pos[1]].append((next_pos, START))
    vertices[pos[1]].append((pos, END))
  if direction == DOWN:
    vertices[pos[1]].append((pos, START))
    vertices[next_pos[1]].append((next_pos, END))

  pos = next_pos

for vertex_list in vertices.values():
  vertex_list.sort()

segments = []
pixels_in_segments = 0
previous_y = 0
next_segments = []
result = 0
for y in sorted(vertices):
  if pixels_in_segments > 0:
    result += pixels_in_segments * (y - previous_y - 1)
  next_segments = set(segments)
  for vertex, event in vertices[y]:
    if event == START:
      next_segments |= {vertex[0]}
    if event == END:
      next_segments -= {vertex[0]}
  next_segments = sorted(next_segments)
  result += pixels_in_row(mix_segments(segments, next_segments))
  previous_y = y
  segments = next_segments
  pixels_in_segments = sum(map(lambda p:p[1] - p[0] + 1, batched(segments, 2)))

print(result)
