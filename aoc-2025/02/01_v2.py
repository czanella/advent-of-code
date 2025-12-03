from math import log, floor, ceil

def sum_multiples(a, b, k):
  if a % k != 0:
    a += k - a % k
  b -= b % k
  if b < a:
    return 0
  n = (b - a) // k + 1
  return n * (a + b) // 2

def sum_invalid_codes_with_size(a, b, size):
  p = 10 ** size + 1
  a = max(a, 10 ** (2 * size - 1))
  b = min(b, 10 ** (2 * size) - 1)
  return sum_multiples(a, b, p)

def digits(n):
  return floor(log(n, 10) + 1)

def sum_invalid_codes(a, b):
  size_min = ceil(digits(a) / 2)
  size_max = floor(digits(b) / 2)
  result = 0
  for size in range(size_min, size_max + 1):
    result += sum_invalid_codes_with_size(a, b, size)

  return result

input = open('./input.txt')
ranges = [
  tuple(int(n) for n in x.split('-'))
  for x in input.read().strip().split(',')
]
input.close()

print(
  sum(
    map(
      lambda x:sum_invalid_codes(*x),
      ranges,
    ),
  ),
)
