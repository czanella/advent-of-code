class Expression:
  def __init__(self, exp):
    if ':' not in exp:
      self.output = exp
      self.f = None
    else:
      body, self.output = exp.split(':')
      self.f = (body[0], body[1], int(body[2:]))

  def eval(self, part):
    result = True
    if self.f:
      left, operand, right = self.f
      if operand == '<':
        result = part[left] < right
      elif operand == '>':
        result = part[left] > right
      else:
        raise ValueError(f'Unknown operand {operand}')

    return self.output if result else None


class Workflow:
  def __init__(self, flow):
    self.name, body = flow[:-1].split('{')
    self.expressions = list(map(Expression, body.split(',')))

  def eval(self, part):
    for expression in self.expressions:
      if result := expression.eval(part):
        return result

    raise ValueError(f'Could not evaluate {self.name} with {part}')


def process_piece(workflows, piece):
  step = 'in'
  while step not in ('R', 'A'):
    step = workflows[step].eval(piece)
  return step


workflows = {}
pieces = []
parsing_workflows = True

for row in map(lambda r:r.strip(), open('./input.txt')):
  if not row:
    parsing_workflows = False
  elif parsing_workflows:
    wf = Workflow(row)
    workflows[wf.name] = wf
  else:
    pieces.append({ k:int(v) for (k, v) in map(lambda x:x.split('='), row[1:-1].split(',')) })

result = 0
for piece in pieces:
  if process_piece(workflows, piece) == 'A':
    result += sum(piece.values())

print(result)
