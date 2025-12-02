def is_invalid(n):
  s = str(n)
  if len(s) % 2 != 0:
    return False
  half = int(len(s) / 2)
  return s[:half] == s[half:]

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
