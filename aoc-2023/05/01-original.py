import re
import sys


def single_map(value, destination, source, step):
  if value >= source and value < source + step:
    return destination + value - source

  return None

def multi_maps(value, maps):
  for number_map in maps:
    if (result := single_map(value, *number_map)) is not None:
      return result

  return value

def parse_list_of_ints(s):
  return list(map(int, re.findall(r'\d+', s)))

input = list(sys.stdin)

seeds = parse_list_of_ints(input[0])
current_map = []
number_maps = [current_map]
reading_map = False
for row in map(parse_list_of_ints, input[1:]):
  if len(row) == 0:
    if reading_map:
      current_map = []
      number_maps.append(current_map)
      reading_map = False
  else:
    current_map.append(row)
    reading_map = True

for number_map in number_maps:
  seeds = list(map(lambda v:multi_maps(v, number_map), seeds))

print(min(seeds))