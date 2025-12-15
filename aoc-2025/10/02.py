from functools import reduce
from scipy.optimize import linprog

def solve_machine(buttons, voltage):
  A = [
    [1 if i in button else 0 for button in buttons]
    for i in range(len(voltage))
  ]
  return linprog(
    c=(1,) * len(buttons),
    A_eq=A,
    b_eq=voltage,
    integrality=1,
  ).fun

def parse_button(s):
  return tuple(
    map(
      int,
      s[1:-1].split(','),
    ),
  )

result = 0
for row in open('./input.txt'):
  lights, *buttons, voltage = row.strip().split(' ')
  buttons = [parse_button(button) for button in buttons]
  voltage = parse_button(voltage)
  result += solve_machine(buttons, voltage)

print(result)
