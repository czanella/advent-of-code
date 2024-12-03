import re

result = 0

for row in open('./input.txt'):
  for command in re.findall(r'mul\(\d+,\d+\)', row):
    x, y = map(int, re.findall(r'\d+', command))
    result += x * y

print(result)
