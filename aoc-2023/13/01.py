import sys


def read_matrix(input):
  result = []
  while (row := next(input, '').strip()) != '':
    result.append(row.strip())

  return result

def read_matrices(input):
  result = []
  while matrix := read_matrix(input):
    result.append(matrix)

  return result

def get_column(matrix, c):
  return ''.join(map(lambda r:r[c], matrix))

def invert_matrix(matrix):
  return list(
    map(
      lambda c: get_column(matrix, c),
      range(len(matrix[0])),
    ),
  )

def check_symmetry(data, n):
  for a, b in zip(range(n - 1, -1, -1), range(n, len(data))):
    if data[a] != data[b]:
      return False

  return True

def find_symmetry(data):
  for i in range(1, len(data)):
    if check_symmetry(data, i):
      return i

  return 0

matrices = read_matrices(sys.stdin)
result = 0
for matrix in matrices:
  if (mirror := find_symmetry(matrix)) != 0:
    result += 100 * mirror
  else:
    result += find_symmetry(invert_matrix(matrix))

print(result)
