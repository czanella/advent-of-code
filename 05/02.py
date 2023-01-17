import re

def parse_stack_row(stacks, row):
  for i, stack in enumerate(stacks):
    char = row[i * 4 + 1]
    if char != ' ':
      stack.insert(0, char)

NUMBER = re.compile(r'\d+')

def parse_move(move):
  result = list(map(int, NUMBER.findall(move)))
  for i in range(1, len(result)):
    result[i] -= 1
  return result

def move_crates(stacks, amount, origin, destination):
  stacks[destination] += stacks[origin][-amount:]
  stacks[origin] = stacks[origin][:-amount]

stacks = []

input = open(0)
for line in input:
  if not stacks:
    for _ in range(len(line) // 4):
      stacks.append([])

  if line.find('[') < 0:
    break
  else:
    parse_stack_row(stacks, line)

input.readline()

for line in input:
  move_crates(stacks, *parse_move(line))

print(''.join(map(lambda s:s[-1], stacks)))