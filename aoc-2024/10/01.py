def neighbors(topomap, pos):
  i, j = pos
  if i > 0:
    yield (i-1, j)
  if i < len(topomap) - 1:
    yield (i+1, j)
  if j > 0:
    yield (i, j-1)
  if j < len(topomap[0]) - 1:
    yield (i, j+1)

def trailhead_score(topomap, pos):
  queue = [pos]
  result = set()
  while queue:
    current = queue.pop(0)
    height = topomap[current[0]][current[1]]
    for neighbor in neighbors(topomap, current):
      if topomap[neighbor[0]][neighbor[1]] == height + 1:
        if height + 1 == 9:
          result.add(neighbor)
        else:
          queue.append(neighbor)

  return len(result)


topomap = list(
  map(
    lambda row:list(map(int, row)),
    map(
      lambda row:row.strip(),
      open('./input.txt'),
    ),
  ),
)

result = 0
for i in range(len(topomap)):
  for j in range(len(topomap[i])):
    if topomap[i][j] == 0:
      result += trailhead_score(topomap, (i, j))

print(result)
