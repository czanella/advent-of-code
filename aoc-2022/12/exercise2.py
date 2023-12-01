heights = []
start_position = None

for row, line in enumerate(open(0)):
  height_row = []
  for column, char in enumerate(line.strip()):
    match char:
      case 'S':
        height_row.append(0)
      case 'E':
        height_row.append(25)
        start_position = (row, column)
      case _:
        height_row.append(ord(char) - ord('a'))
  heights.append(height_row)

path = [[None] * len(height_row) for height_row in heights]
path[start_position[0]][start_position[1]] = 0
stack = [start_position]
best_score = None

directions = (
  (1, 0),
  (-1, 0),
  (0, 1),
  (0, -1),
)

while stack and best_score == None:
  row, column = stack.pop()
  current_height = heights[row][column]
  current_path = path[row][column]

  for d_row, d_column in directions:
    next_row = row + d_row
    next_column = column + d_column

    if next_row < 0 or next_row >= len(heights) or next_column < 0 or next_column >= len(heights[0]):
      continue

    next_height = heights[next_row][next_column]
    next_path = path[next_row][next_column]
    if next_path == None and current_height - next_height <= 1:
      path[next_row][next_column] = current_path + 1
      stack.insert(0, (next_row, next_column))
      if next_height == 0 and best_score == None:
        best_score = current_path + 1

print(best_score)
