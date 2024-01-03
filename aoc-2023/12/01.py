import sys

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

print(input)
