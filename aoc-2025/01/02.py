pos = 50
count = 0
for row in open('./input.txt'):
  ticks = int(row[1:])
  direction = 1 if row[0] == 'R' else -1
  for _ in range(ticks):
    pos += direction
    if pos % 100 == 0:
      count += 1
print(count)
