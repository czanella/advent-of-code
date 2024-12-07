from itertools import chain, product
import re

def sum(a, b):
  return a + b

def mult(a, b):
  return a * b

def concat(a, b):
  return int(str(a) + str(b))

def evaluate(numbers, operations):
  result = 0
  for number, operation in zip(numbers, chain([sum], operations)):
    result = operation(result, number)
  return result

def is_possible(numbers, result):
  for operations in product((sum, mult, concat), repeat=len(numbers) - 1):
    partial = evaluate(numbers, operations)
    if partial == result:
      return True
  return False

result = 0
for i, row in enumerate(map(lambda r:r.strip(), open('./input.txt'))):
  value, *numbers = map(int, re.findall(r'\d+', row))
  if is_possible(numbers, value):
    result += value
  print(f'{i+1} of 850')

print(result)
