import re

def pattern_count(pattern, towels):
  cache = {}
  max_size = max(len(towel) for towel in towels)

  def count(n):
    if n >= len(pattern):
      return 0
    if n in cache:
      return cache[n]
    result = 0
    for size in range(1, max_size + 1):
      if pattern[n:min(n + size, len(pattern))] in towels:
        result += count(n + size) + (1 if n + size == len(pattern) else 0)
    cache[n] = result
    return result

  return count(0)

input = open('./input.txt')

towels = set(re.findall(r'\w+', input.readline()))

input.readline()

result = 0
for row in input.readlines():
  result += pattern_count(row.strip(), towels)


input.close()
print(result)