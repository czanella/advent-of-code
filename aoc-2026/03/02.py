from collections import defaultdict

class Vector(tuple):
    def __add__(self, other):
        return Vector(a + b for a, b in zip(self, other))

    def __sub__(self, other):
        return Vector(a - b for a, b in zip(self, other))

def rotate_vector(v):
    return Vector((v[1], -v[0]))

def check_square(trees, tree, v):
    for _ in range(4):
        if tree not in trees:
            return False
        tree += v
        v = rotate_vector(v)
    return True

trees = set()

for i, row in enumerate(open('./input.txt')):
    for j, char in enumerate(row):
        if char == '#':
            trees.add(Vector((i, j)))

result = 0
for a in trees:
    for b in trees:
        if a == b:
            continue
        if check_square(trees, a, b - a):
            result += 1

print(result//4)
