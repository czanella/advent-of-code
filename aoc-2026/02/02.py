from itertools import combinations_with_replacement, pairwise

waypoints = 'roygbv'
distances = {}
for a, b in combinations_with_replacement(enumerate(waypoints), 2):
    distances[(a[1], b[1])] = b[0] - a[0]
    distances[(b[1], a[1])] = len(waypoints) - (b[0] - a[0])

with open('./input.txt') as input:
    program = input.readline().strip()

waypoint_weights = {w:(n + len(waypoints) - 1) % len(waypoints) + 1 for n,w in enumerate(waypoints)}
program = ''.join(sorted(program, reverse=True, key=lambda c:waypoint_weights[c]))

print(sum(distances[(a, b)] for a, b in pairwise('r' + program)))
