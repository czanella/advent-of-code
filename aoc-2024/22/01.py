def mix(a, b):
  return a ^b

def prune(a):
  return a % 16777216

def generate_secret_number(n):
  n = prune(mix(n * 64, n))
  n = prune(mix(n // 32, n))
  n = prune(mix(n * 2048, n))
  return n

def generate_2000_secrets(n):
  for _ in range(2000):
    n = generate_secret_number(n)
  return n

print(
  sum(
    generate_2000_secrets(int(row.strip())) for row in open('./input.txt')
  )
)