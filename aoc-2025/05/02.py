ranges = []
START = 0
END = 1

for row in open('./input.txt'):
  if not row.strip():
    break

  start, end = map(int, row.strip().split('-'))
  ranges.append((start, START))
  ranges.append((end, END))

ranges.sort()

result = 0
range_count = 0
current_start = 0

for index, type in ranges:
  if type == START:
    if range_count == 0:
      current_start = index
    range_count += 1
  else:
    range_count -= 1
    if range_count == 0:
      result += index - current_start + 1

print(result)
