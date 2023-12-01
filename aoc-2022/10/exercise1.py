cycle = 1
target_cycles = set(range(20, 220 + 1, 40))
X = 1
result = 0

def start_cycle():
  global cycle
  global result
  if cycle in target_cycles:
    result += cycle * X

def end_cycle():
  global cycle
  cycle += 1

for line in open(0):
  command, *params = line.strip().split(' ')
  match command:
    case 'noop':
      start_cycle()
      end_cycle()
    case 'addx':
      start_cycle()
      end_cycle()
      start_cycle()
      end_cycle()
      X += int(params[0])
    case _:
      pass

start_cycle()

print(result)