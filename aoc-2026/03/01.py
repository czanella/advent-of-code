class Vector(tuple):
    def __add__(self, other):
        return Vector(a + b for a, b in zip(self, other))

trees = set()

for i, row in enumerate(open('./input.txt')):
    for j, char in enumerate(row):
        if char == '#':
            trees.add(Vector((i, j)))

width = max(tree[1] for tree in trees)
height = max(tree[0] for tree in trees)

result = 0

for tree in trees:
    for square_size in range(1, min(width + 1 - tree[1], height + 1 - tree[0])):
        v1 = Vector((square_size, 0))
        v2 = Vector((0, square_size))
        t1 = tree
        t2 = tree + v1
        t3 = tree + v2
        t4 = tree + v1 + v2
        if tree + v1 in trees and tree + v2 in trees and tree + v1 + v2 in trees:
            result += 1

print(result)
