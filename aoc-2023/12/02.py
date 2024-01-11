import sys

UNFOLD = 5

def parse_input_row(r):
  springs, groups = r.strip().split(' ')
  groups = tuple(map(int, groups.split(',')))

  springs = '?'.join(UNFOLD * [springs])
  groups *= UNFOLD

  return (springs, groups)

def get_initial_positions(groups):
  result = []
  for i in range(len(groups)):
    result.append(0 if i == 0 else result[i - 1] + groups[i - 1] + 1)

  return tuple(result)

def can_be_placed(springs, group, start):
  if not all(
    map(
      lambda c:c == '#' or c == '?',
      springs[start:start + group],
    ),
  ):
    return False

  end = group + start
  if end > len(springs):
    return False

  return (end == len(springs) or springs[end] != '#') and \
    (start == 0 or springs[start - 1] != '#')

def get_possible_positions(springs, groups):
  spaces = len(springs) - sum(groups) - len(groups) + 1
  initial_positions = get_initial_positions(groups)
  result = []
  for group, initial_position in zip(groups, initial_positions):
    group_results = []
    for pos in range(initial_position, initial_position + spaces + 1):
      if can_be_placed(springs, group, pos):
        group_results.append(pos)
    result.append(group_results)
  return result

def solve_spring(springs, groups):
  possible_positions = get_possible_positions(springs, groups)
  cache = {}

  def solve(spring_position, group_position):
    key = (spring_position, group_position)
    if key in cache:
      return cache[key]

    result = 0

    if group_position >= len(groups):
      result = 1 if all(map(lambda c:c != '#', springs[spring_position:])) else 0
    else:
      for pos in filter(
        lambda p: p >= spring_position,
        possible_positions[group_position],
      ):
        if any(map(lambda c:c == '#', springs[spring_position:pos])):
          break
        result += solve(pos + groups[group_position] + 1, group_position + 1)

    cache[key] = result
    return result

  return solve(0, 0)


input = list(map(parse_input_row, sys.stdin))
print(sum(solve_spring(springs, groups) for springs, groups in input))
