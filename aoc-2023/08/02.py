import re
import sys
from itertools import cycle

input = list(sys.stdin)
directions = input[0].strip()
graph = {}
for line in input[2:]:
  source, dest_1, dest_2 = re.findall(r'\w+', line)
  graph[source] = { 'L': dest_1, 'R': dest_2 }

nodes = list(filter(lambda n:n[-1] == 'A', graph.keys()))
steps = 0
for direction in cycle(directions):
  nodes = list(map(lambda n:graph[n][direction], nodes))
  steps += 1
  if all(map(lambda n:n[-1] == 'Z', nodes)):
    break

print(steps)
