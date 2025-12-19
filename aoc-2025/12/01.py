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
