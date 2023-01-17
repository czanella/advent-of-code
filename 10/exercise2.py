X = 1
beam_position = 0

def start_cycle():
  global beam_position
  if beam_position >= X - 1 and beam_position <= X + 1:
    print('#', end = '')
  else:
    print('.', end = '')

  beam_position += 1
  if beam_position >= 40:
    beam_position = 0
    print()

for line in open(0):
  command, *params = line.strip().split(' ')
  match command:
    case 'noop':
      start_cycle()
    case 'addx':
      start_cycle()
      start_cycle()
      X += int(params[0])
    case _:
      pass

