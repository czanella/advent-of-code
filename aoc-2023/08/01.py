import re
import sys
from itertools import cycle

input = list(sys.stdin)
directions = input[0].strip()
graph = {}
for line in input[2:]:
  source, dest_1, dest_2 = re.findall(r'\w+', line)
  graph[source] = { 'L': dest_1, 'R': dest_2 }

node = 'AAA'
steps = 0
for direction in cycle(directions):
  node = graph[node][direction]
  steps += 1
  if node == 'ZZZ':
    break

print(steps)
