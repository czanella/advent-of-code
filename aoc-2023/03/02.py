import sys
from collections import defaultdict


def is_number(x):
  return x >= '0' and x <= '9'

def is_symbol(x):
  return x == '*'

neighbors = [(dx, dy) for dx in range(-1, 2) for dy in range(-1, 2) if dx != 0 or dy != 0]

def neighbor_gears(engine, i, j):
  for dx, dy in neighbors:
    di = i + dy
    dj = j + dx
    if di >= 0 and \
      di < len(engine) and \
      dj >= 0 and \
      dj < len(engine[0]) and \
      is_symbol(engine[di][dj]):
      yield (di, dj)

engine = list(
  map(
    lambda r:r[:-1],
    sys.stdin,
  )
)

gears_list = defaultdict(set)
result = 0

for i, row in enumerate(engine):
  reading_number = False
  current_number = 0
  gears = set()

  for j, char in enumerate(row):
    if is_number(char):
      if not reading_number:
        reading_number = True
        current_number = 0
        gears = set()

      current_number = current_number * 10 + int(char)
      for gear in neighbor_gears(engine, i, j):
        gears.add(gear)
    else:
      for gear in gears:
        gears_list[gear].add(current_number)

      reading_number = False

  if reading_number:
    for gear in gears:
      gears_list[gear].add(current_number)

result = 0
for nums in gears_list.values():
  if len(nums) == 2:
    nums = list(nums)
    result += nums[0] * nums[1]

print(result)
