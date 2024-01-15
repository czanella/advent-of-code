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

def difference(a, b, limit = 1):
  result = 0
  for ca, cb in zip(a, b):
    if ca != cb:
      result += 1
    if result > limit:
      break

  return result

def check_symmetry(data, n, target = 1):
  total_difference = 0
  for a, b in zip(range(n - 1, -1, -1), range(n, len(data))):
    total_difference += difference(data[a], data[b], target)
    if total_difference > target:
      break

  return total_difference == target

def find_symmetry(data, target = 1):
  for i in range(1, len(data)):
    if check_symmetry(data, i, target):
      return i

  return 0

SMUDGES = 1

matrices = read_matrices(sys.stdin)
result = 0
for matrix in matrices:
  if (mirror := find_symmetry(matrix, SMUDGES)) != 0:
    result += 100 * mirror
  else:
    result += find_symmetry(invert_matrix(matrix), SMUDGES)

print(result)
