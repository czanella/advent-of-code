from itertools import batched, islice
from math import ceil

def blocks(disk, yield_spaces=True):
  id = 0
  for pair in batched(disk, 2):
    for _ in range(pair[0]):
      yield id
    if yield_spaces and len(pair) > 1:
      for _ in range(pair[1]):
        yield -1
    id += 1


def compressed_blocks(disk):
  files_count = ceil(len(disk) / 2)
  reversed_blocks = blocks(reversed(disk), False)
  for block in blocks(disk):
    if block >= 0:
      yield block
    else:
      yield files_count - next(reversed_blocks) - 1


input = open('./input.txt', 'r')
disk = list(map(int, input.readline().strip()))
input.close()
if len(disk) % 2 == 0:
  disk.append(0)

blocks_count = sum(
  map(
    lambda b:b[0],
    batched(disk, 2),
  ),
)

print(
  sum(
    map(
      lambda x:x[0] * x[1],
      enumerate(islice(compressed_blocks(disk), blocks_count)),
    ),
  )
)
