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

def remove_one_item(l):
  for i in range(len(l)):
    yield l[:i] + l[i+1:]

count = 0
for row in open('./input.txt'):
  result = False
  level = list(map(int, row.split(' ')))
  for sub_level in remove_one_item(level):
    if sub_level[1] > sub_level[0]:
      result = is_safe_increasing(sub_level)
    elif sub_level[1] < sub_level[0]:
      result = is_safe_decreasing(sub_level)
    if result:
      break

  count += 1 if result else 0

print(count)
