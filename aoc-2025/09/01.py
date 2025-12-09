from itertools import combinations

points = [tuple(map(int, row.strip().split(','))) for row in open('./input.txt')]
print(
  max(
    (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1) for a, b in combinations(points, 2)
  ),
)
