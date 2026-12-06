from collections import defaultdict, deque
import re

graph = defaultdict(set)
for row in open('./input.txt'):
    light, *neighbors = (int(x) for x in re.findall(r'\d+', row))
    for neighbor in neighbors:
        graph[light].add(neighbor)
        graph[neighbor].add(light)

light_levels = defaultdict(int)
for light, neighbors in graph.items():
    if len(neighbors) < 4:
        light_levels[light] = 0

queue = deque(light_levels)
while queue:
    next_queue = deque()
    for light in queue:
        for neighbor in graph[light]:
            if neighbor in light_levels:
                continue
            light_levels[neighbor] = light_levels[light] + 1
            next_queue.append(neighbor)
    queue = next_queue

print(max(light_levels, key=lambda x:light_levels[x]))
