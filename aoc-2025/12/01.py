from itertools import chain
import re

digits_re = re.compile(r'\d+')

def parse_piece(piece):
  return tuple(
    tuple(p for p, l in enumerate(row) if l == '#')
    for row in piece
  )

def piece_dimensions(piece):
  return (max(max(row) + 1 for row in piece if row), len(piece))

def rotate_piece(piece):
  return tuple(
    tuple(y for y, row in enumerate(reversed(piece)) if x in row)
    for x in range(piece_dimensions(piece)[0])
  )

def flip_piece(piece):
  piece_width = piece_dimensions(piece)[0]
  return tuple(
    tuple(sorted(piece_width - piece_x - 1 for piece_x in row))
    for row in piece
  )

def all_piece_variations(piece):
  visited = set()
  for p in (piece, flip_piece(piece)):
    for _ in range(4):
      if p not in visited:
        visited.add(p)
        yield p
      p = rotate_piece(p)

def generate_positions(grid_width, grid_height, piece):
  for piece_variation in all_piece_variations(piece):
    piece_width, piece_height = piece_dimensions(piece_variation)
    h_space = grid_width - piece_width + 1
    for y in range(grid_height - piece_height + 1):
      for x in range(h_space):
        positions = []
        for piece_y, piece_row in enumerate(piece_variation):
          positions += [piece_x + x + (piece_y + y) * grid_width for piece_x in piece_row]
        yield(tuple(positions))

def remove_positions(grid, position_set):
  for grid_index in chain(map(lambda p:p[0], position_set)):
    if grid_index in grid:
      grid[grid_index] -= position_set

def add_position_to_grid(grid, position):
  for grid_index in position[0]:
    if grid_index in grid:
      grid[grid_index].add(position)

def algorithm_x(grid, pieces, partial_solution=None):
  if partial_solution is None:
    partial_solution = []

  # If there are no more pieces or the grid is fully occupied, then we found a result
  if not pieces or not grid:
    yield tuple(partial_solution)

  # Find the grid cell (column in Dancing Links table) with less possible positions
  cell, cell_positions = min(grid.items(), key=lambda c:len(c[1]))
  del grid[cell]

  # Iterates through the positions in the cell, attempting to solve with each one
  for candidate in cell_positions:
    # Add the candidate to the partial solution
    partial_solution.append(candidate)

    # Removes from the grid all cells covered by the candidate
    removed_cells = {}
    for candidate_cell in candidate[0]:
      if candidate_cell in grid:
        removed_cells[candidate_cell] = grid[candidate_cell]
        del grid[candidate_cell]
    for removed_cell_set in removed_cells.values():
      remove_positions(grid, removed_cell_set)

    # The candidate's piece must also be removed
    candidate_positions = pieces[candidate[1]]
    del pieces[candidate[1]]
    remove_positions(grid, candidate_positions)

    # Recursive call
    yield from algorithm_x(grid, pieces, partial_solution)

    # Reverse the piece removal
    for candidate_position in candidate_positions:
      add_position_to_grid(grid, candidate_position)
    pieces[candidate[1]] = candidate_positions

    # Restore the cells covered by the candidate
    for removed_cell_set in removed_cells.values():
      for removed_position in removed_cell_set:
        add_position_to_grid(grid, removed_position)

    for removed_cell_id, removed_cell_set in removed_cells.items():
      grid[removed_cell_id] = removed_cell_set


inside_piece = False
piece_list = []
current_piece = []
problems = []

for row in map(lambda r:r.strip(), open('./sample.txt')):
  if '#' in row:
    current_piece.append(row)
    inside_piece = True
  else:
    if inside_piece:
      piece_list.append(parse_piece(current_piece))
      inside_piece = False
      current_piece = []

  if 'x' in row:
    digits = tuple(int(d) for d in digits_re.findall(row))
    problems.append((digits[:2], digits[2:]))

grid_size, pieces_count = problems[0]
pieces = {x:set() for x in range(sum(pieces_count))}
grid = {x:set() for x in range(grid_size[0] * grid_size[1])}
piece_index = 0
for current_piece, piece_count in zip(piece_list, pieces_count):
  for _ in range(piece_count):
    for position in generate_positions(*grid_size, current_piece):
      add_position_to_grid(grid, (position, piece_index))
      pieces[piece_index].add((position, piece_index))
    piece_index += 1

solution_generator = algorithm_x(grid, pieces)
print(next(solution_generator))
