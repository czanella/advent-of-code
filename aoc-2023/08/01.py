import re
import sys

input = list(sys.stdin)
directions = input[0].strip()
graph = {}
for line in input[2:]:
  source, dest_1, dest_2 = re.findall(r'\w+', line)
  graph[source] = [dest_1, dest_2]

print(graph)
