import re

TOKENS = re.compile(r'(\[|\]|\d+)')

def parse_expression(e):
  stack = []
  current_list = []

  for token in TOKENS.findall(e):
    match token:
      case '[':
        stack.append(current_list)
        current_list = []
      case ']':
        stack[-1].append(current_list)
        current_list = stack.pop()
      case _:
        current_list.append(int(token))

  return current_list[0]

def compare_numbers(a, b):
  if a == b:
    return 0
  return -1 if a < b else 1

def compare_lists(a, b):
  for i in range(min(len(a), len(b))):
    result = compare_items(a[i], b[i])
    if result != 0:
      return result

  return compare_numbers(len(a), len(b))

def compare_items(a, b):
  if type(a) == int and type(b) == int:
    return compare_numbers(a, b)

  if type(a) == int and type(b) == list:
    return compare_lists([a], b)

  if type(a) == list and type(b) == int:
    return compare_lists(a, [b])

  return compare_lists(a, b)

index = 1
result = 0
input = open(0)
line = input.readline()
while line:
  e1 = parse_expression(line)
  e2 = parse_expression(input.readline())
  input.readline()
  line = input.readline()
  if compare_items(e1, e2) == -1:
    result += index
  index += 1

print(result)