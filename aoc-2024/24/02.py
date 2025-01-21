commands = {
  'AND': lambda a, b: a & b,
  'OR': lambda a, b: a | b,
  'XOR': lambda a, b: a ^ b,
}

def solver(initial_values, connections):
  cache = {}

  def inner(wire):
    if wire in initial_values:
      return initial_values[wire]
    if wire not in cache:
      source, command, destination = connections[wire]
      source_value = inner(source)
      destination_value = inner(destination)
      cache[wire] = commands[command](source_value, destination_value)
    return cache[wire]

  return inner

def bits_to_ten(bits):
  result = 0
  for bit in bits:
    result = 2 * result + bit
  return result

def ten_to_bits(n):
  result = []
  while n:
    result.append(n % 2)
    n //= 2
  result.reverse()
  return result

def print_bits(bits, spaces=0):
  print(' ' * spaces, end='')
  for bit in bits:
    print(bit, end='')
  print()

def solve(initial_values, connections):
  command_solver = solver(initial_values, connections)
  keys = sorted(filter(lambda k:k[0] == 'z', connections), reverse=True)

  return map(command_solver, keys)

def extract_bits(key, initial_values):
  return map(
    lambda k:initial_values[k],
    sorted(
      filter(
        lambda k:k[0] == key,
        initial_values,
      ),
      reverse=True,
    ),
  )

initial_values = {}
connections = {}

parsing_initial_values = True
for row in map(lambda r:r.strip(), open('./input.txt')):
  if not row:
    parsing_initial_values = False
  elif parsing_initial_values:
    wire, value = row.split(':')
    initial_values[wire] = int(value)
  else:
    source, command, destination, _, wire = row.split(' ')
    connections[wire] = [source, command, destination]

x = extract_bits('x', initial_values)
y = extract_bits('y', initial_values)
z = solve(initial_values, connections)

print_bits(x, spaces=1)
print_bits(y, spaces=1)
print('--------------')
print_bits(z)
