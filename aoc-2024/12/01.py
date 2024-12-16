def neighbors(pos):
  yield (pos[0] - 1, pos[1])
  yield (pos[0] + 1, pos[1])
  yield (pos[0], pos[1] - 1)
  yield (pos[0], pos[1] + 1)

def paint(garden, pos, visited):
  area = 0
  perimeter = 0
  letter = garden[pos]
  queue = [pos]

  while queue:
    current = queue.pop(0)
    if current in visited:
      continue
    visited.add(current)
    area += 1
    for neighbor in neighbors(current):
      if neighbor not in garden or garden[neighbor] != letter:
        perimeter += 1
      else:
        queue.append(neighbor)

  return area * perimeter


garden = {}
width = 0
height = 0
for i, row in enumerate(open('./input.txt')):
  height = max(height, i)
  for j, letter in enumerate(row.strip()):
    width = max(width, j)
    garden[(i, j)] = letter

width += 1
height += 1

visited = set()
result = 0
for i in range(height):
  for j in range(width):
    pos = (i, j)
    if pos not in visited:
      result += paint(garden, pos, visited)

print(result)
