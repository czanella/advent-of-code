import re
import sys
from functools import reduce
from itertools import zip_longest
from math import ceil, floor, sqrt


def parse_list_of_ints(s):
  return list(map(int, re.findall(r'\d+', s)))


def baskara(a, b, c):
  delta = sqrt(b * b - 4 * a * c)
  return((-b + delta) / (2 * a), (-b - delta) / (2 * a))


def run_race(time, distance):
  a, b = baskara(-1, time, -distance)
  return ceil(b - 1) - floor(a + 1) + 1


input = list(sys.stdin)
times = parse_list_of_ints(input[0])
distances = parse_list_of_ints(input[1])

print(
  reduce(
    lambda x, y: x * y,
    map(
      lambda x:run_race(*x),
      zip_longest(times, distances),
    ),
  ),
)
