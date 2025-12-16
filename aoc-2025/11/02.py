from collections import defaultdict

def memoize(f):
  cache = {}
  def inner(*args):
    key = hash(args)
    if key not in cache:
      cache[key] = f(*args)
    return cache[key]

  return inner

graph = {}

for row in open('./input.txt'):
  source, children = row.strip().split(': ')
  graph[source] = set(children.split(' '))

@memoize
def find_paths(source):
  if source == 'out':
    return {
      'none': 1,
      'fft': 0,
      'dac': 0,
      'fftdac': 0,
    }

  result = defaultdict(lambda:0)
  for child in graph[source]:
    child_paths = find_paths(child)
    for key in child_paths:
      result[key] += child_paths[key]
  if source == 'fft':
    result = {
      'none': 0,
      'fft': result['fft'] + result['none'],
      'dac': 0,
      'fftdac': result['dac'] + result['fftdac'],
    }
  if source == 'dac':
    result = {
      'none': 0,
      'fft': 0,
      'dac': result['dac'] + result['none'],
      'fftdac': result['fft'] + result['fftdac'],
    }
  return result

print(find_paths('svr')['fftdac'])
