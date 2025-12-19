positions = {}
pieces = {}
used_pieces = []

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

def all_piece_rotations(piece):
  visited = set()
  p = piece
  for _ in range(4):
    if p not in visited:
      visited.add(p)
      yield p
    p = rotate_piece(p)

def generate_positions(grid_width, grid_height, piece, piece_label):
  for piece_rotation in all_piece_rotations(piece):
    piece_width, piece_height = piece_dimensions(piece_rotation)
    h_space = grid_width - piece_width + 1
    for y in range(grid_height - piece_height + 1):
      for x in range(h_space):
        positions = []
        for piece_y, piece_row in enumerate(piece_rotation):
          positions += [piece_x + x + (piece_y + y) * grid_width for piece_x in piece_row]
        yield(tuple(positions), piece_label)
