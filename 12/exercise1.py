heights = []
start_position = None
end_position = None

for row, line in enumerate(open(0)):
  height_row = []
  for column, char in enumerate(line.strip()):
    match char:
      case 'S':
        height_row.append(0)
        start_position = (row, column)
      case 'E':
        height_row.append(25)
        end_position = (row, column)
      case _:
        height_row.append(ord(char) - ord('a'))
  heights.append(height_row)

path = [[None] * len(height_row) for height_row in heights]
path[start_position[0]][start_position[1]] = 0
stack = [start_position]

while stack and path[end_position[0]][end_position[1]] == None:
  row, column = stack.pop()
  current_height = heights[row][column]
  current_path = path[row][column]

  if row > 0 and path[row - 1][column] == None:
    next_height = heights[row - 1][column]
    if next_height - current_height <= 1:
      path[row - 1][column] = current_path + 1
      stack.insert(0, (row - 1, column))

  if row < len(heights) - 1 and path[row + 1][column] == None:
    next_height = heights[row + 1][column]
    if next_height - current_height <= 1:
      path[row + 1][column] = current_path + 1
      stack.insert(0, (row + 1, column))

  if column > 0 and path[row][column - 1] == None:
    next_height = heights[row][column - 1]
    if next_height - current_height <= 1:
      path[row][column - 1] = current_path + 1
      stack.insert(0, (row, column - 1))

  if column < len(heights[0]) - 1 and path[row][column + 1] == None:
    next_height = heights[row][column + 1]
    if next_height - current_height <= 1:
      path[row][column + 1] = current_path + 1
      stack.insert(0, (row, column + 1))

print(path[end_position[0]][end_position[1]])
