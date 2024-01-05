import sys

UNFOLD = 1

def parse_input_row(r):
  springs, groups = r.strip().split(' ')
  groups = tuple(map(int, groups.split(',')))

  springs = '?'.join(UNFOLD * [springs])
  groups *= UNFOLD

  return (springs, groups)

input = list(map(parse_input_row, sys.stdin))
