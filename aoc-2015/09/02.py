from collections import defaultdict
from itertools import permutations, pairwise

distances = defaultdict(lambda: defaultdict(int))

for row in open('./input.txt'):
    tokens = row.strip().split(' ')
    d = int(tokens[-1])
    distances[tokens[0]][tokens[2]] = d
    distances[tokens[2]][tokens[0]] = d

result = 0

for path in permutations(distances.keys()):
    path_length = sum(distances[a][b] for a, b in pairwise(path))
    result = max(result, path_length)

print(result)
