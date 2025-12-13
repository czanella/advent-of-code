from functools import reduce
from collections import defaultdict

def parse_lights(s):
  return reduce(
    lambda a,b:a|b,
    map(
      lambda x:1 << x[0],
      filter(
        lambda x:x[1] == '#',
        enumerate(s[1:-1]),
      ),
    ),
  )

def parse_button(s):
  return reduce(
    lambda a,b:a|b,
    map(
      lambda x:1 << int(x),
      s[1:-1].split(','),
    ),
  )

def solve_machine(target, buttons, size):
  graph = defaultdict(set)
  for i in range(1 << size):
    for button in buttons:
      graph[i].add(i ^ button)

  visited = set()
  queue = [(0, 0)]
  while queue:
    current, steps = queue[0]
    queue = queue[1:]
    if current == target:
      return steps
    if current in visited:
      continue
    visited.add(current)
    for neighbor in graph[current]:
      queue.append((neighbor, steps + 1))
    
result = 0
for row in open('./input.txt'):
  lights, *buttons, voltage = row.strip().split(' ')
  size = len(lights) - 2
  lights = parse_lights(lights)
  buttons = [parse_button(button) for button in buttons]
  result += solve_machine(lights, buttons, size)

print(result)
