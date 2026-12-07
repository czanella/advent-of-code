from collections import defaultdict
import re

class Vector(tuple):
    def __add__(self, other):
        return Vector(a + b for a, b in zip(self, other))
    
    def __sub__(self, other):
        return Vector(a - b for a, b in zip(self, other))
    
    def __mul__(self, other):
        if not isinstance(other, int) and not isinstance(other, float):
            raise ValueError('Can only multiply Vector by number')
        return Vector(other * x for x in self)
    
    def __rmul__(self, other):
        return self * other

# Solves a linear system of equations:
# | a c |   | x |   | e |
# | b d | * | y | = | f |
def solve_system(a, b, c, d, e, f):
    det = a * d - b * c
    x = (e * d - f * c) / det
    y = (a * f - b * e) / det
    return Vector((x, y))


graph = defaultdict(set)
for row in open('./input.txt'):
    light, *neighbors = (int(x) for x in re.findall(r'\d+', row))
    for neighbor in neighbors:
        graph[light].add(neighbor)
        graph[neighbor].add(light)

base_lights = {
    1: Vector((47,30)),
    2: Vector((29,59)),
    3: Vector((56,35)),
}

target_light = 2026


# Find the light IDs in one of the borders
border = next(x for x in graph if len(graph[x]) == 2)
row = [border]
visited = set([border])
while len(row) == 1 or len(graph[border]) == 3:
    border = next(x for x in graph[border] if len(graph[x]) < 4 and x not in visited)
    row.append(border)
    visited.add(border)


# Move from row to row, storing the coordinates of the desired light IDs
row_index = 0
coordinates = {}
while any(map(lambda x:x is not None, row)):
    for column_index, x in enumerate(row):
        if x in base_lights or x == target_light:
            coordinates[row[column_index]] = Vector((row_index, column_index))
        row[column_index] = next((n for n in graph[x] if n not in visited), None)
        visited.add(row[column_index])
    row_index += 1


# Map the target light to global coordinates
lights = list(base_lights)
vector_a = coordinates[lights[1]] - coordinates[lights[0]]
vector_b = coordinates[lights[2]] - coordinates[lights[0]]
delta = coordinates[target_light] - coordinates[lights[0]]

va, vb = solve_system(*vector_a, *vector_b, *delta)


# Map global coordinates to base lights
vector_a = base_lights[lights[1]] - base_lights[lights[0]]
vector_b = base_lights[lights[2]] - base_lights[lights[0]]
result = vector_a * va + vector_b * vb + base_lights[lights[0]]
print(result)
