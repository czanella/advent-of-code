max_value = 0
current = 0

for line in open('input01.txt'):
  try:
    current += int(line)
  except:
    max_value = max(max_value, current)
    current = 0

max_value = max(max_value, current)

print(max_value)
