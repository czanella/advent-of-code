import re
from functools import cmp_to_key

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

expressions = [
  parse_expression(line)
  for line
  in filter(lambda l: len(l.strip()) > 0, open(0))
]

marker_1 = [[2]]
marker_2 = [[6]]
expressions.append(marker_1)
expressions.append(marker_2)

expressions = sorted(expressions, key=cmp_to_key(compare_items))
index_1 = expressions.index(marker_1) + 1
index_2 = expressions.index(marker_2) + 1

print(index_1 * index_2)