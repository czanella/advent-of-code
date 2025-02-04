# NOTE: this script doesn't solve the problem; it merely sorts the expressions in the
# input file so it's easier to notice patterns and find which expressions are wrong
from itertools import chain

class Expression:
  def __init__(self, s):
    a, command, b, _, output = s.split(' ')
    self.a, self.b = sorted((a, b))
    self.command = command
    self.output = output

  def dependencies(self, expressions):
    queue = [self]
    while queue:
      current = queue.pop(0)
      if current.a in expressions:
        queue.append(expressions[current.a])
      if current.b in expressions:
        queue.append(expressions[current.b])
      yield current

  def sort_key(self):
    return (
      0 if self.output[0] == 'z' else 1,
      (1 if self.a[0] in ('x', 'y') else 0) + (1 if self.b[0] in ('x', 'y') else 0),
      self.command,
    )

  def __str__(self):
    return f'{self.a} {self.command} {self.b} -> {self.output}'

  def __hash__(self):
    return hash((self.a, self.command, self.b, self.output))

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

pairs = (
  ('nqk', 'z07'),
  ('fgt', 'pcp'),
  ('fpq', 'z24'),
  ('srn', 'z32'),
)

for a, b in pairs:
  expressions[a].output, expressions[b].output = expressions[b].output, expressions[a].output
  expressions[a], expressions[b] = expressions[b], expressions[a]

expressions_set = set()

for z_key in sorted(filter(lambda k:k[0] == 'z', expressions)):
  print(f'({int(z_key[1:])})')
  bit_expressions = set(
    filter(
      lambda e:e not in expressions_set,
      expressions[z_key].dependencies(expressions),
    ),
  )
  expressions_set |= bit_expressions
  for expression in sorted(
    bit_expressions,
    key=lambda e:e.sort_key(),
  ):
    print(expression)
  print('---------------')

print(','.join(sorted(chain(*pairs))))
