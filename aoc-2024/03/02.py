import re

result = 0
enabled = True

for row in open('./input.txt'):
  for command in re.findall(r'(mul\(\d+,\d+\)|do\(\)|don\'t\(\))', row):
    if command == 'do()':
      enabled = True
    elif command == 'don\'t()':
      enabled = False
    elif enabled:
      x, y = map(int, re.findall(r'\d+', command))
      result += x * y

print(result)
