import re

DIRECTIONS = (
  (1,0),
  (1,1),
  (0,1),
  (-1,1),
  (-1,0),
  (-1,-1),
  (0,-1),
  (1,-1),
)

def check_xmas(grid, i, j, direction, word):
  for x in range(len(word)):
    di = x * direction[0] + i
    dj = x * direction[1] + j
    if di < 0 or di >= len(grid) or dj < 0 or dj >= len(grid[0]) or grid[di][dj] != word[x]:
      return False

  return True

count = 0
word = 'XMAS'
grid = [list(row.strip()) for row in open('./input.txt')]
for i, row in enumerate(grid):
  for j, letter in enumerate(row):
    for direction in DIRECTIONS:
      if check_xmas(grid, i, j, direction, word):
        count += 1

print(count)
