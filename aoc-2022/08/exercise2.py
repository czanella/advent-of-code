from functools import reduce

def vision_right(forest, row, column):
  score = 0
  tree = forest[row][column]
  for x in range(column + 1, len(forest[row])):
    other_tree = forest[row][x]
    score += 1
    if other_tree >= tree:
      break

  return score

def vision_left(forest, row, column):
  score = 0
  tree = forest[row][column]
  for x in range(column - 1, -1, -1):
    other_tree = forest[row][x]
    score += 1
    if other_tree >= tree:
      break

  return score

def vision_down(forest, row, column):
  score = 0
  tree = forest[row][column]
  for x in range(row + 1, len(forest)):
    other_tree = forest[x][column]
    score += 1
    if other_tree >= tree:
      break

  return score

def vision_up(forest, row, column):
  score = 0
  tree = forest[row][column]
  for x in range(row - 1, -1, -1):
    other_tree = forest[x][column]
    score += 1
    if other_tree >= tree:
      break

  return score

def vision_score(forest, row, column):
  return reduce(
      lambda a, b: a * b,
      map(
        lambda f:f(forest, row, column),
        (
          vision_right,
          vision_left,
          vision_up,
          vision_down,
        ),
      ),
    )

forest = [list(map(int, row.strip())) for row in open(0)]
print(
  max(
    vision_score(forest, row, column)
    for row in range(len(forest))
    for column in range(len(forest[0]))
  )
)
