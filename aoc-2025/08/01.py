from math import sqrt
from itertools import combinations
from collections import defaultdict
from functools import reduce

INPUT_FILE = './input.txt'
CONNECTIONS_COUNT = 1000

def euclidean_distance(a, b):
  return sqrt(sum(map(lambda x: (x[0] - x[1])**2, zip(a,b))))

boxes = [tuple(map(int, row.strip().split(','))) for row in open(INPUT_FILE)]
distances = sorted((euclidean_distance(a, b), a, b) for a, b in combinations(boxes, 2))[:CONNECTIONS_COUNT]
connections = defaultdict(list)
for _, a, b in distances:
  connections[a].append(b)
  connections[b].append(a)

circuits = {box:index for box, index in zip(boxes, range(len(boxes)))}
visited = set()

for box in connections:
  circuit_index = circuits[box]
  queue = [box]
  while queue:
    current, queue = queue[0], queue[1:]
    if current in visited:
      continue
    visited.add(current)
    circuits[current] = circuit_index
    queue += connections[current]

circuit_counts = defaultdict(lambda:0)
for circuit_index in circuits.values():
  circuit_counts[circuit_index] += 1

circuit_sizes = sorted(circuit_counts.values(), key=lambda x:-x)[:3]
print(reduce(lambda a,b:a*b, circuit_sizes))
