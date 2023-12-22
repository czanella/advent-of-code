import re
import sys
from itertools import zip
from math import sqrt


def parse_list_of_ints(s):
  return list(map(int, re.findall(r'\d+', s)))


def baskara(a, b, c):
  delta = sqrt(b * b - 4 * a * c)
  return((-b + delta) / (2 * a), (-b - delta) / (2 * a))


def run_race(time, distance):
  return baskara(-1, time, -distance)


input = list(sys.stdin)
times = parse_list_of_ints(input[0])
distances = parse_list_of_ints(input[1])

for time, distance in zip(times, distances):
  print(run_race(time, distance))
