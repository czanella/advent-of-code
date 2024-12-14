from math import floor, log10

def digits(n):
  return floor(log10(n)) + 1

def blink(stones):
  for stone in stones:
    if stone == 0:
      yield 1
    elif (size := digits(stone)) % 2 == 0:
      splitter = pow(10, size / 2)
      yield stone // splitter
      yield stone % splitter
    else:
      yield stone * 2024

input = open('./input.txt')
stones = list(map(int, input.readline().strip().split(' ')))
for i in range(25):
  stones = [*blink(stones)]
print(len(stones))