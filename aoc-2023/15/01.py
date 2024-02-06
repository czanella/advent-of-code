import sys


def hash_function(s):
  result = 0
  for char in s:
    result = (result + ord(char)) * 17 % 256
  return result

print(
  sum(
    map(
      hash_function,
      next(sys.stdin).strip().split(','),
    ),
  ),
)
