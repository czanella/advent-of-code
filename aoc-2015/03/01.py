class Vector(tuple):
    def __add__(self, other):
        return Vector(x + y for x, y in zip(self, other))

    def __radd__(self, other):
        return self.__add__(other)

DIRECTIONS = {
    '^': Vector((1, 0)),
    'v': Vector((-1, 0)),
    '>': Vector((0, 1)),
    '<': Vector((0, -1)),
}

pos = Vector((0, 0))
houses = {pos}
for row in open('./input.txt'):
    for d in row:
        pos += DIRECTIONS[d]
        houses.add(pos)

print(len(houses))
