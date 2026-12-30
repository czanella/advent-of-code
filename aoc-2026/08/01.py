def get_password(seed, start, length):
    p = 1
    while len(seed) < start + length:
        seed += ''.join(reversed(seed[p-1:2*p-1]))
        p += 1
    return seed[start-1:start+length-1]


seed, start, length = [row for row in open('./input.txt')]
seed = seed.strip().split(' ')[-1]
start = int(start.strip().split(' ')[-1])
length = int(length.strip().split(' ')[-1])

print(get_password(seed, start, length))
