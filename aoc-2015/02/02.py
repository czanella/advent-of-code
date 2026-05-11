result = 0
for row in open('./input.txt'):
    l1, l2, l3 = map(int, row.strip().split('x'))
    _, s1, s2 = min(
        (l1 * l2, l1, l2),
        (l2 * l3, l2, l3),
        (l1 * l3, l1, l3),
    )
    result += 2 * (s1 + s2) + l1 * l2 * l3
print(result)
