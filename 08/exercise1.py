def find_visibles_in_row(row):
  max = -1
  results = set()
  for index, tree in enumerate(row):
    if tree > max:
      results.add(index)
      max = tree

  max = -1
  for index, tree in reversed(list(enumerate(row))):
    if tree > max:
      results.add(index)
      max = tree

  return results

def columns(forest):
  for col in range(len(forest[0])):
    yield [forest[row][col] for row in range(len(forest))]

def find_visibles(forest):
  row_visibles = set()
  for row_index, row in enumerate(forest):
    row_visibles |= set(
      (row_index, column_index) for column_index in find_visibles_in_row(row)
    )

  column_visibles = set()
  for column_index, column in enumerate(columns(forest)):
    column_visibles |= set(
      (row_index, column_index) for row_index in find_visibles_in_row(column)
    )

  return row_visibles | column_visibles

forest = [list(map(int, row.strip())) for row in open(0)]
print(len(find_visibles(forest)))
