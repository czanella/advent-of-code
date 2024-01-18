import sys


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

def compute_weight(input):
  result = 0
  for column in range(len(input[0])):
    for row in range(len(input)):
      if input[row][column] == 'O':
        result += len(input) - row

  return result

def cycle(input):
  move_north(input)
  move_west(input)
  move_south(input)
  move_east(input)
  return compute_weight(input)

input = list(map(lambda r:list(r.strip()), sys.stdin))
results = set()
result_list = []

for i in range(1000000000):
  result = cycle(input)
  if result in results:
    cycle_start = result_list.index(result)
    result_index = (1000000000 - cycle_start) % (i - cycle_start) + cycle_start - 1
    print(result_list[result_index])
    break
  result_list.append(result)
  results.add(result)
