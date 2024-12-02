def neighbors(grid, i, j):
  if i > 0:
    yield (i - 1, j)
  if i < len(grid) - 1:
    yield (i + 1, j)
  if j > 0:
    yield (i, j - 1)
  if j < len(grid[0]) - 1:
    yield (i, j + 1)

def fill(grid, i, j):
  count = 0
  queue = [(i,j)]
  while len(queue) > 0:
    cI, cJ = queue.pop(0)
    if grid[cI][cJ] != '.':
      continue
    grid[cI][cJ] = '*'
    count += 1
    for neighbor in neighbors(grid, cI, cJ):
      queue.append(neighbor)

  return count


DIRECTIONS = {
  'R': (1,0),
  'D': (0,1),
  'L': (-1,0),
  'U': (0,-1),
}

minX = 0
maxX = 0
minY = 0
maxY = 0

border = {(0,0)}
x = 0
y = 0

for row in open('./input.txt'):
  direction, distance, _ = row.split(' ')
  distance = int(distance)

  dx, dy = DIRECTIONS[direction]
  for _ in range(distance):
    x += dx
    y += dy
    border.add((x,y))
    minX = min(x, minX)
    maxX = max(x, maxX)
    minY = min(y, minY)
    maxY = max(y, maxY)

grid = []
for i in range(minY, maxY + 1):
  grid.append(['.'] * (maxX - minX + 1))

for x, y in border:
  grid[y - minY][x - minX] = '#'

count = 0
for i in range(len(grid)):
  if grid[i][0] == '.':
    count += fill(grid, i, 0)
  if grid[i][len(grid[i]) - 1] == '.':
    count += fill(grid, i, len(grid[i]) - 1)

for j in range(len(grid[0])):
  if grid[0][j] == '.':
    count += fill(grid, 0, j)
  if grid[len(grid) - 1][j] == '.':
    count += fill(grid, len(grid) - 1, j)

print((maxX - minX + 1)*(maxY - minY + 1) - count)
