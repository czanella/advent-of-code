class Cell:
    def __init__(self, initial_state = 0):
        self.state = initial_state
        self.next_state = 0
        self.neighbors = set()

    def step(self):
        live_neighbors = sum(n.state for n in self.neighbors)
        if self.state == 1:
            self.next_state = live_neighbors == 2 or live_neighbors == 3
        else:
            self.next_state = live_neighbors == 3

    def commit(self):
        self.state = self.next_state

    def add_neighbor(self, neighbor):
        self.neighbors.add(neighbor)


cells = [
    [Cell(1 if c == '#' else 0) for c in row.strip()]
    for row in open('./input.txt')
]

def neighbors(row, col, width, height):
    for i in range(row - 1, row + 2):
        for j in range(col - 1, col + 2):
            if i == row and j == col:
                continue
            if i >= 0 and j >= 0 and i < height and j < width:
                yield (i, j)

def print_cells(cells):
    for row in cells:
        print(''.join('#' if cell.state == 1 else '.' for cell in row))

for i, row in enumerate(cells):
    for j, cell in enumerate(row):
        for ni, nj in neighbors(i, j, len(row), len(cells)):
            cell.add_neighbor(cells[ni][nj])


for _ in range(100):
    for row in cells:
        for cell in row:
            cell.step()
    for row in cells:
        for cell in row:
            cell.commit()

print(sum(sum(cell.state for cell in row) for row in cells))
