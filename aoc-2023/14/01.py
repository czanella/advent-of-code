import sys


def column(data, n):
  return map(lambda r:r[n], data)

def compute_weight(rocks, n):
  result = 0
  position = 0
  for i, rock in enumerate(rocks):
    if rock == 'O':
      result += (n - position)
      position += 1
    elif rock == '#':
      position = i + 1

  return result

input = list(map(lambda r:r.strip(), sys.stdin))

result = 0
for i in range(len(input[0])):
  result += compute_weight(column(input, i), len(input))

print(result)
