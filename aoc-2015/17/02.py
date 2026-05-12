from itertools import combinations

input_file = './input.txt'
liters = 150

containers = [int(row) for row in open(input_file)]

def compute_minimal_containers(containers, liters):
    for i in range(1, len(containers) + 1):
        for c in combinations(containers, i):
            if sum(c) == liters:
                return i

minimal_containers = compute_minimal_containers(containers, liters)

result = 0
for c in combinations(containers, minimal_containers):
    if sum(c) == liters:
        result += 1

print(result)
