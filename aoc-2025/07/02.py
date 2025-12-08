input = open('./input.txt')
first_row = next(input).strip()
beams = [0] * len(first_row)
beams[first_row.find('S')] = 1

for row in input:
  for pos, c in enumerate(row):
    if c == '^':
      beams[pos-1] += beams[pos]
      beams[pos+1] += beams[pos]
      beams[pos] = 0

print(sum(beams))