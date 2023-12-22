import re
import sys
from math import ceil, floor, sqrt


def parse_line_of_int(s):
  return int(''.join(re.findall(r'\d+', s)))


def baskara(a, b, c):
  delta = sqrt(b * b - 4 * a * c)
  return((-b + delta) / (2 * a), (-b - delta) / (2 * a))


def run_race(time, distance):
  a, b = baskara(-1, time, -distance)
  return ceil(b - 1) - floor(a + 1) + 1


input = list(sys.stdin)
time = parse_line_of_int(input[0])
distance = parse_line_of_int(input[1])

print(run_race(time, distance))
