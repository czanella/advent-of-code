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

rolls = ['.' + row.strip() + '.' for row in open('./input.txt')]
rolls = ['.' * len(rolls[0]), *rolls, '.' * len(rolls[0])]

result = 0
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
        result += 1

print(result)
