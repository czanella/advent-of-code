def in_ranges(n, ranges):
  for a, b in ranges:
    if n >= a and n <= b:
      return 1
  return 0

ranges = []
result = 0
parsing_ranges = True

for row in open('./input.txt'):
  if not row.strip():
    parsing_ranges = False
    continue

  if parsing_ranges:
    ranges.append(tuple(map(int, row.strip().split('-'))))
  else:
    result += in_ranges(int(row), ranges)

print(result)
