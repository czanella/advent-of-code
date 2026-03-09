import re

NUMBERS_RE = re.compile(r'\d+')

result = 0

for row in map(lambda r:r.strip(), open('./input.txt')):
  numbers = [int(x) for x in NUMBERS_RE.findall(row)]
  if len(numbers) > 2:
    width, height, *pieces = numbers
    if (width // 3) * (height // 3) >= sum(pieces):
      result += 1

print(result)
