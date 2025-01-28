COMMANDS = {
  'AND': lambda x,y: x & y,
  'OR': lambda x,y: x | y,
  'XOR': lambda x,y: x ^ y,
}

class Expression:
  def __init__(self, s):
    a, command, b, _, output = s.split(' ')
    self.a, self.b = sorted((a, b))
    self.command = command
    self.output = output

  def eval(self, expressions, initial_values):
    v1, v2 = (
      initial_values[v] if v in initial_values else expressions[v].eval(expressions, initial_values)
      for v in (self.a, self.b)
    )
    return COMMANDS[self.command](v1, v2)

  def __str__(self):
    return f'{self.a} {self.command} {self.b} -> {self.output}'


initial_values = {}
expressions = {}

parsing_initial_values = True
for row in map(lambda r:r.strip(), open('./input.txt')):
  if not row:
    parsing_initial_values = False
  elif parsing_initial_values:
    wire, value = row.split(':')
    initial_values[wire] = int(value)
  else:
    exp = Expression(row)
    expressions[exp.output] = exp

initial_values = {
  **{f'x{i//10}{i%10}': 1 if i % 2 == 0 else 0 for i in range(45)},
  **{f'y{i//10}{i%10}': 1 if i % 2 == 0 else 0 for i in range(45)},
}
initial_values['x00'] = 1

for z_key in sorted(filter(lambda k:k[0] == 'z', expressions), reverse=True):
  print(expressions[z_key].eval(expressions, initial_values), end='')
print()

