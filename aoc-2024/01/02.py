from collections import defaultdict

setX = set()
countY = defaultdict(lambda:0)
for row in open('./input.csv'):
  x, y = map(int, row.split(','))
  setX.add(x)
  countY[y] += 1

print(
  sum(
    map(
      lambda i:i*countY[i],
      setX,
    ),
  ),
)
