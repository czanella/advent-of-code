import re

def pattern_possible(pattern, towels):
  cache = {}
  max_size = max(len(towel) for towel in towels)

  def possible(n):
    if n >= len(pattern):
      return True
    if n in cache:
      return cache[n]
    result = False
    for size in range(1, max_size + 1):
      if pattern[n:n + size] in towels:
        result = possible(n + size)
      if result:
        break
    cache[n] = result
    return result

  return possible(0)

input = open('./input.txt')

towels = set(re.findall(r'\w+', input.readline()))

input.readline()

result = 0
for row in input.readlines():
  pattern = row.strip()
  partial_result = pattern_possible(pattern, towels)
  if partial_result:
    result += 1

input.close()
print(result)