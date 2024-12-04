DOWN_RIGHT = (1,1)
UP_RIGHT = (-1,1)
DOWN_LEFT = (1,-1)
UP_LEFT = (-1,-1)

XS = (
  (
    (UP_LEFT, DOWN_RIGHT),
    (DOWN_LEFT, UP_RIGHT),
  ),
  (
    (UP_LEFT, DOWN_RIGHT),
    (UP_RIGHT, DOWN_LEFT),
  ),
  (
    (UP_RIGHT, DOWN_LEFT),
    (DOWN_RIGHT, UP_LEFT),
  ),
  (
    (DOWN_LEFT, UP_RIGHT),
    (DOWN_RIGHT, UP_LEFT),
  ),
)


def check_xmas(grid, i, j, direction, word):
  for x in range(len(word)):
    di = x * direction[0] + i
    dj = x * direction[1] + j
    if di < 0 or di >= len(grid) or dj < 0 or dj >= len(grid[0]) or grid[di][dj] != word[x]:
      return False

  return True

count = 0
word = 'MAS'
grid = [list(row.strip()) for row in open('./input.txt')]
for i in range(1, len(grid) - 1):
  for j in range(1, len(grid[i]) - 1):
    for x in XS:
      found = True
      for start, direction in x:
        di = i + start[0]
        dj = j + start[1]
        if not check_xmas(grid, di, dj, direction, word):
          found = False
          break
      if found:
        count += 1

print(count)
