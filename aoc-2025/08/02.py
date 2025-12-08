from math import sqrt
from heapq import heappush, heappop
from itertools import combinations
from collections import defaultdict

INPUT_FILE = './input.txt'

def euclidean_distance(a, b):
  return sqrt(sum(map(lambda x: (x[0] - x[1])**2, zip(a,b))))

boxes = [tuple(map(int, row.strip().split(','))) for row in open(INPUT_FILE)]
connections = defaultdict(list)
for a, b in combinations(boxes, 2):
  d = euclidean_distance(a, b)
  connections[a].append((d, b))
  connections[b].append((d, a))


queue = [(0, None, boxes[0])]
visited = set()
largest_segment = queue[0]
while queue:
  segment = heappop(queue)
  current = segment[2]
  if current in visited:
    continue
  visited.add(current)
  largest_segment = max(segment, largest_segment)
  for distance, next_node in connections[current]:
    heappush(queue, (distance, current, next_node))

print(largest_segment[1][0] * largest_segment[2][0])
