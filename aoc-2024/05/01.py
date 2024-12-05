from collections import defaultdict

rules = defaultdict(lambda:set())
updates = []

parsing_rules = True
for row in open('./input.txt'):
  row = row.strip()
  if not row:
    parsing_rules = False
  elif parsing_rules:
    a, b = map(int, row.split('|'))
    rules[a].add(b)
  else:
    updates.append(list(map(int, row.split(','))))

result = 0
for update in updates:
  past = set()
  for n in update:
    if rules[n] & past:
      break
    past.add(n)
  else:
    result += update[len(update) // 2]

print(result)
