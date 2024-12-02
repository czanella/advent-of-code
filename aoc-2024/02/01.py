def is_safe_increasing(level):
  for i in range(1, len(level)):
    diff = level[i] - level[i - 1]
    if diff < 1 or diff > 3:
      return False

  return True

def is_safe_decreasing(level):
  for i in range(1, len(level)):
    diff = level[i - 1] - level[i]
    if diff < 1 or diff > 3:
      return False

  return True

count = 0
for row in open('./input.txt'):
  result = False
  level = list(map(int, row.split(' ')))
  if level[1] > level[0]:
    result = is_safe_increasing(level)
  elif level[1] < level[0]:
    result = is_safe_decreasing(level)

  count += 1 if result else 0

print(count)
