from itertools import batched

def is_invalid_k(s, k):
  return len(set(batched(s,k))) == 1

def is_invalid(n):
  s = str(n)
  for size in range(1,len(s) // 2 + 1):
    if is_invalid_k(s, size):
      return True

  return False

input = open('./input.txt')
ranges = [
  tuple(int(n) for n in x.split('-'))
  for x in input.read().strip().split(',')
]
input.close()

result = 0
for a, b in ranges:
  for n in range(a,b+1):
    if is_invalid(n):
      result += n

print(result)
