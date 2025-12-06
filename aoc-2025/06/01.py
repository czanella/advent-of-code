from functools import reduce

ops = {
  '*': lambda x, y: x*y,
  '+': lambda x, y: x+y,
}

input = list(open('./input.txt'))
values = [[int(x) for x in row.split()] for row in input[:-1]]
operations = [ops[x] for x in input[-1].split()]

def compute_column(values, operations, col):
  return reduce(operations[col], map(lambda x:x[col], values))

print(
  sum(
    compute_column(values, operations, i) for i in range(len(operations))
  ),
)
