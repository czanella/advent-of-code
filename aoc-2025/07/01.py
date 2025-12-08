beams = set()
input = open('./input.txt')

beams.add(next(input).find('S'))
result = 0

for row in input:
  for pos, c in enumerate(row):
    if c == '^' and pos in beams:
      beams.remove(pos)
      beams.add(pos-1)
      beams.add(pos+1)
      result += 1

print(result)
