import re

index_row = re.compile(r'^\d+:$')
problem_row = re.compile(r'\d+')

piece_sizes = []
current_piece = 0

impossible = 0
trivial = 0
difficult = []

for row in map(lambda r:r.strip(), open('./input.txt')):
  if index_row.match(row):
    piece_sizes.append(0)
  elif '#' in row:
    piece_sizes[-1] += len(list(filter(lambda x:x == '#', row)))
  elif ':' in row:
    width, height, *pieces = [int(x) for x in problem_row.findall(row)]
    bits_count = sum(map(lambda x:x[0]*x[1], zip(piece_sizes, pieces)))
    if bits_count > width * height:
      impossible += 1
      continue
    if (width // 3) * (height // 3) >= sum(pieces):
      trivial += 1
      continue
    difficult.append(row)

print('Impossible', impossible)
print('Trivial', trivial)
print('Difficult', len(difficult))
