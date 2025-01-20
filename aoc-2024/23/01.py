from collections import defaultdict

connections = set()
computers = defaultdict(set)
for row in map(lambda r:r.strip(), open('./input.txt')):
  connection = tuple(sorted(row.split('-')))
  connections.add(connection)
  computers[connection[0]].add(connection[1])

count = 0
for (a, b) in connections:
  for c in filter(
    lambda x:x > b,
    computers[a] & computers[b],
  ):
    if any(map(lambda x:x[0] == 't', (a, b, c))):
      count += 1

print(count)
