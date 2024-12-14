from itertools import batched

def add_file_to_space(block, file):
  if file[1] > block[-1]:
    return False

  remaining_space = block[-1] - file[1]
  block[-1] = file
  block.append(remaining_space)

  return True


def move_files(disk):
  for i in range(len(disk) - 1, 0, -1):
    for j in range(i):
      if add_file_to_space(disk[j], disk[i][0]):
        disk[i-1][-1] += disk[i][0][1]
        disk[i][0] = None
        break


def blocks(disk):
  pos = 0
  for block in disk:
    for file in block[:-1]:
      if not file:
        continue
      file_id, file_size = file
      for _ in range(file_size):
        yield (file_id, pos)
        pos += 1
    pos += block[-1]


input = open('./input.txt', 'r')
disk = list(map(int, input.readline().strip()))
input.close()
if len(disk) % 2 != 0:
  disk.append(0)
disk = map(list, batched(disk, 2))
disk = list(map(lambda x:[(x[0], x[1][0]), x[1][1]], enumerate(disk)))

move_files(disk)
print(
  sum(
    map(
      lambda x:x[0] * x[1],
      blocks(disk),
    ),
  ),
)
