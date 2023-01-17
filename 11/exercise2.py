import re
from functools import reduce

NUMBER = re.compile(r'\d+')

operations = {
  '+': lambda a, b: a + b,
  '-': lambda a, b: a - b,
  '*': lambda a, b: a * b,
  '/': lambda a, b: a / b,
}

def parse_operation(line):
  _, expression = line.split('=')
  operand1, operation, operand2 = expression.strip().split(' ')
  
  def inner(old):
    n1 = old if operand1 == 'old' else int(operand1)
    n2 = old if operand2 == 'old' else int(operand2)
    return operations[operation](n1, n2)

  return inner


class Monkey:
  def __init__(self, items, operation, criteria):
    self.items = items
    self.operation = operation
    self.criteria = criteria

  def play_round(self, monkeys, cycle_size):
    inspections = 0
    while self.items:
      item = self.items[0]
      self.items = self.items[1:]
      item = self.operation(item) % cycle_size
      next_monkey = self.criteria[1] if item % self.criteria[0] == 0 else self.criteria[2]
      monkeys[next_monkey].items.append(item)
      inspections += 1

    return inspections

  def __str__(self):
    return ','.join(map(str, self.items))

def parse_monkey(input):
  input.readline()
  items = list(map(int, NUMBER.findall(input.readline())))
  operation = parse_operation(input.readline())
  criteria = (
    int(NUMBER.findall(input.readline())[0]),
    int(NUMBER.findall(input.readline())[0]),
    int(NUMBER.findall(input.readline())[0]),
  )
  input.readline()
  return Monkey(items, operation, criteria)

input = open(0)
monkeys = [parse_monkey(input) for _ in range(8)]
inspections_count = [0] * len(monkeys)
cycle_size = reduce(
  operations['*'],
  set(monkey.criteria[0] for monkey in monkeys)
)

for x in range(10000):
  for i, monkey in enumerate(monkeys):
    inspections_count[i] += monkey.play_round(monkeys, cycle_size)

inspections_count.sort()
print(inspections_count[-2] * inspections_count[-1])
