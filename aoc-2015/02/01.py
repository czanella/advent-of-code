result = 0
for row in open('./input.txt'):
    l1, l2, l3 = map(int, row.strip().split('x'))
    s1 = l1 * l2
    s2 = l2 * l3
    s3 = l3 * l1
    result += 2 * (s1 + s2 + s3) + min(s1, s2, s3)
print(result)
