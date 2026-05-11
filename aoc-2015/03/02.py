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

santa = Vector((0, 0))
robot = Vector((0, 0))
houses = {santa,robot}
for row in open('./input.txt'):
    for i, d in enumerate(row):
        if i % 2 == 0:
            santa += DIRECTIONS[d]
            houses.add(santa)
        else:
            robot += DIRECTIONS[d]
            houses.add(robot)

print(len(houses))
