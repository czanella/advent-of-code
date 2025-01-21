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

command_solver = solver(initial_values, connections)
keys = sorted(filter(lambda k:k[0] == 'z', connections), reverse=True)
result = 0
for bit in map(command_solver, keys):
  result = 2 * result + bit

print(result)
