class MatrixNode:
  def __init__(self):
    self.up = self
    self.down = self
    self.left = self
    self.right = self

  def connect_right(self, other):
    self.right = other
    other.left = self

  def connect_down(self, other):
    self.down = other
    other.up = self

  def disconnect(self):
    self.right.left = self.left
    self.left.right = self.right
    self.down.up = self.up
    self.up.down = self.down

  def reconnect(self):
    self.right.left = self
    self.left.right = self
    self.down.up = self
    self.up.down = self


class ColumnHeader(MatrixNode):
  def __init__(self, is_essential=True):
    self.count = 0
    self.is_essential = is_essential

  def add(self, node):
    self.up.connect_down(node)
    node.connect_down(self)
    self.count += 1


class RowHeader(MatrixNode):
  def __init__(self, descriptor):
    self.descriptor = descriptor

  def disconnect_row(self):
    p = self.right
    while p != self:
      p.disconnect()
      p = p.right
    self.disconnect()

  def reconnect_row(self):
    self.reconnect()
    p = self.left
    while p != self:
      p.reconnect()
      p = p.left

class SparseMatrix:
  def __init__(self, column_descriptors):
    self.header = MatrixNode()
    p = self.header
    for column_descriptor in column_descriptors:
      p.connect_right(ColumnHeader(column_descriptor))
      p = p.right
    p.connect_right(self.header)

  def add_row(self, row_descriptor, row):
    row_header = RowHeader(row_descriptor)
    