import re

input = open('./input.txt')

A = int(re.findall(r'\d+', input.readline())[0])
B = int(re.findall(r'\d+', input.readline())[0])
C = int(re.findall(r'\d+', input.readline())[0])
input.readline()
program = [int(x) for x in re.findall(r'\d+', input.readline())]
input.close()

p = 0
output = []

def combo():
  global p
  global A
  global B
  global C
  if program[p + 1] == 4:
    return A
  elif program[p + 1] == 5:
    return B
  elif program[p + 1] == 6:
    return C
  else:
    return program[p + 1]

def run_command():
  global p
  global A
  global B
  global C
  if program[p] == 0:
    A //= 2 ** combo()
    p += 2
  elif program[p] == 1:
    B ^= program[p + 1]
    p += 2
  elif program[p] == 2:
    B = combo() % 8
    p += 2
  elif program[p] == 3:
    if A != 0:
      p = program[p + 1]
    else:
      p += 2
  elif program[p] == 4:
    B ^= C
    p += 2
  elif program[p] == 5:
    output.append(combo() % 8)
    p += 2
  elif program[p] == 6:
    B = A // 2 ** combo()
    p += 2
  elif program[p] == 7:
    C = A // 2 ** combo()
    p += 2
  else:
    raise ValueError(f'Unknown command on position {p}')

while p < len(program):
  run_command()

print(','.join(str(x) for x in output))
