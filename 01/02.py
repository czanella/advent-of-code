max_values = [0, 0, 0]
current = 0

def add_value(l, v):
  return sorted(l + [v])[1:]

for line in open('input01.txt'):
  try:
    current += int(line)
  except:
    max_values = add_value(max_values, current)
    current = 0

max_values = add_value(max_values, current)

print(sum(max_values))
