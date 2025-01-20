from collections import defaultdict

graph = defaultdict(set)
computers = set()
for row in map(lambda r:r.strip(), open('./input.txt')):
  a, b = row.split('-')
  graph[a].add(a)
  graph[b].add(b)
  graph[a].add(b)
  graph[b].add(a)
  computers.add(a)
  computers.add(b)

def largest_lan(lan, common):
  result = lan
  for candidate in filter(lambda x:x > lan[-1], common):
    next_lan = (*lan, candidate)
    next_common = common & graph[candidate]
    if all(x in next_common for x in next_lan):
      next_result = largest_lan(next_lan, next_common)
      if len(next_result) > len(result):
        result = next_result

  return result

result = []
for computer in computers:
  candidate = largest_lan((computer,), graph[computer])
  if len(candidate) > len(result):
    result = candidate

print(','.join(sorted(result)))
