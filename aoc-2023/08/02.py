import re
import sys
from itertools import cycle


def find_z(graph, directions, node):
  steps = 0
  for direction in cycle(directions):
    if node[-1] == 'Z':
      return steps
    node = graph[node][direction]
    steps += 1

def lcd(a, b):
  return a if b == 0 else lcd(b, a % b)

def lcm(numbers):
  result = numbers[0]
  for number in numbers[1:]:
    result = number * result / lcd(number, result)
  return result

input = list(sys.stdin)
directions = input[0].strip()
graph = {}
for line in input[2:]:
  source, dest_1, dest_2 = re.findall(r'\w+', line)
  graph[source] = { 'L': dest_1, 'R': dest_2 }

nodes = list(filter(lambda n:n[-1] == 'A', graph.keys()))
steps = list(map(lambda n:find_z(graph, directions, n), nodes))
print(lcm(steps))
