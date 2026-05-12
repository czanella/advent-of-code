from collections import defaultdict
from itertools import permutations, pairwise

def parse_row(r):
    tokens = r.strip()[:-1].split(' ')
    return (tokens[0], tokens[-1], int(tokens[3]) * (-1 if tokens[2] == 'lose' else 1))

amounts_of_happiness = defaultdict(dict)

for p1, p2, amount in map(parse_row, open('./input.txt')):
    amounts_of_happiness[p1][p2] = amount

people = list(amounts_of_happiness.keys())
for p in people:
    amounts_of_happiness['me'][p] = 0
    amounts_of_happiness[p]['me'] = 0

result = 0
people = amounts_of_happiness.keys()
for order in permutations(people):
    result = max(
        result,
        sum(amounts_of_happiness[p1][p2] + amounts_of_happiness[p2][p1] for p1, p2 in pairwise(order + (order[0],)))
    )

print(result)
