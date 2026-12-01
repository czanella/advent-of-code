from heapq import nsmallest
from collections import defaultdict

count = defaultdict(int)
for id in map(int, open('./input.txt')):
    count[id] += 1

x, y, z = nsmallest(3, ((b, a) for a, b in count.items()))
print(x[1] * y[1] * z[1])
