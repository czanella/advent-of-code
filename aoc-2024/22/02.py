from collections import defaultdict

def mix(a, b):
  return a ^ b

def prune(a):
  return a & 16777215

def generate_secret_number(n):
  n = prune(mix(n << 6, n))
  n = prune(mix(n >> 5, n))
  n = prune(mix(n << 11, n))
  return n

def find_best_offers(n, rounds=2000):
  queue = []
  result = {}
  for _ in range(rounds):
    previous = n
    n = generate_secret_number(n)
    diff = n % 10  - previous % 10
    queue.append(diff)
    queue = queue[-4:]
    if len(queue) == 4:
      key = tuple(queue)
      if key not in result:
        result[key] = n % 10

  return result

result = defaultdict(lambda:0)

for i, row in enumerate(open('./input.txt')):
  offers = find_best_offers(int(row.strip()))
  for key, value in offers.items():
    result[key] += value
  if i % 100 == 0:
    print(i)

print(max((v, k) for (k, v) in result.items()))
