from itertools import product

def parse_object(lock):
  result = [0] * len(lock[0])
  for i, row in enumerate(lock[1:]):
    for j, char in enumerate(row):
      if char == '#':
        result[j] = i + 1

  return result

def fit(key, lock):
  return all(map(lambda x:x <= 5, map(sum, zip(key, lock))))

locks = []
keys = []

object = []

def process_object(obj):
  object_type = locks
  if object[0][0] == '.':
    object_type = keys
    object.reverse()
  object_type.append(parse_object(object))

for row in map(lambda r:r.strip(), open('./input.txt')):
  if not row:
    process_object(object)
    object = []
  else:
    object.append(row)

if object:
  process_object(object)
  object = []

result = 0
for key, lock in product(keys, locks):
  if fit(key, lock):
    result += 1

print(result)
