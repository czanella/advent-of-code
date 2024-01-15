import sys


def is_number(x):
  return x >= '0' and x <= '9'

def is_symbol(x):
  return not is_number(x) and x != '.'

neighbors = [(dx, dy) for dx in range(-1, 2) for dy in range(-1, 2) if dx != 0 or dy != 0]

def has_neighbor_symbol(engine, i, j):
  for dx, dy in neighbors:
    di = dy + i
    dj = dx + j
    if di >= 0 and \
      di < len(engine) and \
      dj >= 0 and \
      dj < len(engine[0]) and \
      is_symbol(engine[di][dj]):
      return True

  return False

engine = list(
  map(
    lambda r:r[:-1],
    sys.stdin,
  )
)

result = 0

for i, row in enumerate(engine):
  reading_number = False
  current_number = 0
  valid_number = False

  for j, char in enumerate(row):
    if is_number(char):
      if not reading_number:
        reading_number = True
        current_number = 0
        valid_number = False

      current_number = current_number * 10 + int(char)
      valid_number = valid_number or has_neighbor_symbol(engine, i, j)
    else:
      if valid_number:
        result += current_number

      reading_number = False
      current_number = 0
      valid_number = False

  if reading_number and valid_number:
    result += current_number

print(result)
