import re

class Machine():
  def __init__(self, ax=0, bx=0, px=0, ay=0, by=0, py=0):
    self.ax = ax
    self.bx = bx
    self.px = px
    self.ay = ay
    self.by = by
    self.py = py

  def solve(self):
    det = self.ax * self.by - self.ay * self.bx
    if det == 0:
      raise ValueError('Determinant is 0!')

    a = (self.px * self.by - self.py * self.bx) / det
    b = (self.ax * self.py - self.ay * self.px) / det

    return 3 * a + b if a % 1 == 0 and b % 1 == 0 else None

def parse_row(row):
  return map(int, re.findall(r'\d+', row))

result = 0
machine = Machine()
for row in open('./input.txt'):
  if row.startswith('Button A'):
    (machine.ax, machine.ay) = parse_row(row)
  elif row.startswith('Button B'):
    (machine.bx, machine.by) = parse_row(row)
  elif row.startswith('Prize'):
    (machine.px, machine.py) = parse_row(row)
    machine.px += 10000000000000
    machine.py += 10000000000000
    machine_result = machine.solve()
    if machine_result is not None:
      result += machine_result
    machine = Machine()

print(result)
