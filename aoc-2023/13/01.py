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

matrices = read_matrices(sys.stdin)
print(matrices)
