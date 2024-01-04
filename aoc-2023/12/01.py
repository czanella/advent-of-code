import sys


def arrangements(groups, size):
  pos = []
  for i in range(len(groups)):
    if i == 0:
      pos.append(0)
    else:
      pos.append(pos[-1] + groups[i - 1] + 1)
  
  groups_size = sum(groups) + len(groups) - 1
  spaces = size - groups_size
  
  while pos[0] <= spaces:
    yield tuple(pos)
    i = len(pos) - 1
    pos[i] += 1
    i -= 1
    while pos[-1] + groups[-1] > size and i >= 0:
      pos[i] += 1
      for j in range(i + 1, len(groups)):
        pos[j] = pos[j - 1] + groups[j - 1] + 1
      i -= 1


def arrangement_to_spring(groups, positions, size):
  p = 0
  for group, position in zip(groups, positions):
    for _ in range(p, position):
      yield '.'
    for _ in range(position, position + group):
      yield '#'
    p = position + group
  
  for _ in range(p, size):
    yield '.'


def match_springs(spring, target):
  for s, t in zip(spring, target):
    if s != t and s != '?':
      return False
  
  return True


input = map(
  lambda r:r.strip().split(' '),
  sys.stdin,
)

input = list(
  map(
    lambda x:(x[0], tuple(map(int, x[1].split(',')))),
    input,
  ),
)

result = 0
for springs, groups in input:
  for positions in arrangements(groups, len(springs)):
    if match_springs(
      springs,
      arrangement_to_spring(groups, positions, len(springs)),
    ):
      result += 1

print(result)
