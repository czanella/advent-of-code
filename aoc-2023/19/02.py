from functools import reduce

class Expression:
  def __init__(self, exp):
    if ':' not in exp:
      self.output = exp
      self.f = None
    else:
      body, self.output = exp.split(':')
      self.f = (body[0], body[1], int(body[2:]))

  def slice(self, part_ranges):
    if not self.f:
      return (part_ranges, None)

    left, operand, right = self.f
    if operand == '<':
      return (
        {**part_ranges, left: [part_ranges[left][0], min(part_ranges[left][1], right - 1)]},
        {**part_ranges, left: [max(part_ranges[left][0], right), part_ranges[left][1]]},
      )
    else:
      return (
        {**part_ranges, left: [max(part_ranges[left][0], right + 1), part_ranges[left][1]]},
        {**part_ranges, left: [part_ranges[left][0], min(part_ranges[left][1], right)]},
      )


class Workflow:
  def __init__(self, flow):
    self.name, body = flow[:-1].split('{')
    self.expressions = list(map(Expression, body.split(',')))


def prod(items):
  return reduce(lambda a, b: a * b, items)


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

def process_workflow(workflow_key, part_ranges):
  if workflow_key == 'R':
    return 0

  if workflow_key == 'A':
    return prod(max(0, b - a + 1) for [a, b] in part_ranges.values())

  workflow = workflows[workflow_key]
  result = 0
  for expression in workflow.expressions:
    part_ranges_left, part_ranges = expression.slice(part_ranges)
    result += process_workflow(expression.output, part_ranges_left)

  return result

print(process_workflow('in', {
  'x': [1, 4000],
  'm': [1, 4000],
  'a': [1, 4000],
  's': [1, 4000],
}))
