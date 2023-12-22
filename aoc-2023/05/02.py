import re
import sys
from itertools import batched, chain, pairwise


def parse_list_of_ints(s):
  return list(map(int, re.findall(r'\d+', s)))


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


def find_segment(number_map, n):
  a = 0
  b = len(number_map)
  while a + 1 < b:
    m = (a + b) // 2
    if number_map[m][0] <= n:
      a = m
    else:
      b = m

  return a


def eval_segment(segment, n):
  return n - segment[0] + segment[1]


def eval_map(number_map, n):
  return eval_segment(number_map[find_segment(number_map, n)], n)


def slice_map(number_map, a, b=None):
  start_x = a[1]
  start_segment = find_segment(number_map, start_x)
  end_segment = None
  if b:
    end_x = eval_segment(a, b[0] - 1)
    end_segment = find_segment(number_map, end_x)

  yield (a[0], eval_segment(number_map[start_segment], start_x))
  for i in range(
    start_segment + 1,
    end_segment + 1 if end_segment is not None else len(number_map),
  ):
    yield (number_map[i][0] - start_x + a[0], number_map[i][1])


def compose_map(source_map, destination_map):
  result = []

  for a, b in pairwise(chain(source_map, [None])):
    result += list(slice_map(destination_map, a, b))

  return result


def min_value(number_map, a, b):
  start_segment = find_segment(number_map, a)
  end_segment = find_segment(number_map, b)

  return min(
    eval_map(number_map, a),
    eval_map(number_map, b),
    *map(lambda x:x[1], number_map[start_segment + 1:end_segment])
  )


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

composed_map = number_maps[0]
for number_map in number_maps[1:]:
  composed_map = compose_map(composed_map, number_map)

print(
  min(
    map(
      lambda x:min_value(composed_map, x[0], x[0] + x[1] - 1),
      batched(seeds, 2),
    ),
  ),
)
