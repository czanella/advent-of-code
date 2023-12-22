import re
import sys
from itertools import pairwise


def extrapolate(numbers):
  if all(map(lambda n:n == 0, numbers)):
    return 0

  new_numbers = list(map(lambda x:x[1] - x[0], pairwise(numbers)))
  return numbers[-1] + extrapolate(new_numbers)


def parse_list_of_ints(s):
  return list(map(int, re.findall(r'\n+', s)))

print(
  sum(
    map(
      extrapolate,
      map(
        parse_list_of_ints,
        sys.stdin,
      )
    )
  )
)