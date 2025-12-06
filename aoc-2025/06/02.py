from functools import reduce

def read_column(input, col):
  result = 0
  i = 0
  while input[i][col] == ' ':
    i += 1

  while i < len(input) and input[i][col] != ' ':
    result = 10 * result + int(input[i][col])
    i += 1

  return result

ops = {
  '*': lambda x, y: x*y,
  '+': lambda x, y: x+y,
}

input = [row[:-1] for row in open('./input.txt')]
values = input[:-1]
operations = input[-1]
buffer = []
result = 0
i = len(operations) - 1
while i >= 0:
  buffer.append(read_column(values, i))
  if operations[i] != ' ':
    result += reduce(ops[operations[i]], buffer)
    buffer = []
    i -= 2
  else:
    i -= 1

print(result)
