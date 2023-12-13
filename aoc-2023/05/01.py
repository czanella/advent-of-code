import re
import sys


def build_map(inputs):
  result = []
  for m in sorted(inputs, key=lambda x:x[1]):
    if len(result) > 0 and result[-1][0] == m[1]:
      result.pop()
    result.append((m[1], m[0]))
    result.append((m[1] + m[2], m[1] + m[2]))
  if result[0][0] != 0:
    result.insert(0, (0, 0))

  return result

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

number_maps = list(map(build_map, number_maps))

for number_map in number_maps:
  print(number_map)
