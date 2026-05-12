from itertools import combinations

input_file = './input.txt'
liters = 150

containers = [int(row) for row in open(input_file)]
result = 0

for i in range(1, len(containers) + 1):
    for c in combinations(containers, i):
        if sum(c) == liters:
            result += 1
print(result)
