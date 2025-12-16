graph = {}

for row in open('./input.txt'):
  source, children = row.strip().split(': ')
  graph[source] = set(children.split(' '))

cache = {}
def count_paths(source):
  if not source in cache:
    if 'out' in graph[source]:
      cache[source] = 1
    else:
      cache[source] = sum(count_paths(child) for child in graph[source])
  return cache[source]

print(count_paths('you'))
