import sys


def build_empty_map(input):
  return list(
    map(
      lambda r:[0] * len(r),
      input,
    )
  )

def move_north(input):
  for column in range(len(input[0])):
    position = 0
    for row in range(len(input)):
      if input[row][column] == 'O':
        input[row][column] = '.'
        input[position][column] = 'O'
        position += 1
      elif input[row][column] == '#':
        position = row + 1

def move_south(input):
  for column in range(len(input[0])):
    position = len(input) - 1
    for row in range(len(input) - 1, -1, -1):
      if input[row][column] == 'O':
        input[row][column] = '.'
        input[position][column] = 'O'
        position -= 1
      elif input[row][column] == '#':
        position = row - 1

def move_west(input):
  for row in range(len(input)):
    position = 0
    for column in range(len(input[0])):
      if input[row][column] == 'O':
        input[row][column] = '.'
        input[row][position] = 'O'
        position += 1
      elif input[row][column] == '#':
        position = column + 1

def move_east(input):
  for row in range(len(input)):
    position = len(input[0]) - 1
    for column in range(len(input[0]) - 1, -1, -1):
      if input[row][column] == 'O':
        input[row][column] = '.'
        input[row][position] = 'O'
        position -= 1
      elif input[row][column] == '#':
        position = column - 1

def cycle(input):
  move_north(input)
  move_west(input)
  move_south(input)
  move_east(input)

def input_to_string(input):
  return '\n'.join(map(lambda row: ''.join(row), input))

input = list(map(lambda r:list(r.strip()), sys.stdin))

print(input_to_string(input))
print()

for _ in range(3):
  cycle(input)
  print(input_to_string(input))
  print()
