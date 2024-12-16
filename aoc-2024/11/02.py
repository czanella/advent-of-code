from math import floor, log10

cache = {}

def digits(n):
  return floor(log10(n)) + 1

def blink(stone, blinks):
  key = (stone, blinks)
  if key in cache:
    return cache[key]

  if blinks == 0:
    return 1

  result = 0
  if stone == 0:
    result = blink(1, blinks - 1)
  elif (size := digits(stone)) % 2 == 0:
    splitter = pow(10, size / 2)
    result = blink(stone // splitter, blinks - 1) + blink(stone % splitter, blinks - 1)
  else:
    result = blink(stone * 2024, blinks - 1)

  cache[key] = result
  return result

input = open('./input.txt')
stones = list(map(int, input.readline().strip().split(' ')))
print(
  sum(
    map(
      lambda stone:blink(stone, 75),
      stones,
    ),
  ),
)
