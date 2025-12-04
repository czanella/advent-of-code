DIRECTIONS = (
  (-1, -1), (-1, 0), (-1, 1),
  (0, -1), (0, 1),
  (1, -1), (1, 0), (1, 1),
)

def neighbors(rolls, i, j):
  for d in DIRECTIONS:
    yield rolls[i + d[0]][j + d[1]]

def count_items(i):
  result = 0
  for _ in i:
    result += 1
  return result

def remove_rolls(rolls):
  to_remove = []
  for i in range(len(rolls)):
    row = rolls[i]
    for j in range(len(row)):
      if rolls[i][j] == '@':
        if count_items(
          filter(
            lambda x:x == '@',
            neighbors(rolls, i, j),
          ),
        ) < 4:
          to_remove.append((i, j))

  for i, j in to_remove:
    rolls[i][j] = '.'

  return len(to_remove)

rolls = [list('.' + row.strip() + '.') for row in open('./input.txt')]
rolls = [['.'] * len(rolls[0]), *rolls, ['.'] * len(rolls[0])]

result = 0
while removed := remove_rolls(rolls):
  result += removed

print(result)
