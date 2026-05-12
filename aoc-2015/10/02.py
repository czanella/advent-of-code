def look_and_say(n):
    count = 0
    current = None
    for digit in n:
        if digit != current:
            if count > 0:
                yield count
                yield current
            count = 1
            current = digit
        else:
            count += 1
            
    yield count
    yield current

def count_iter(i):
    result = 0
    for _ in i:
        result += 1
    return result

input = open('./input.txt')
n = [int(d) for d in input.read().strip()]
input.close()

for _ in range(50):
    n = look_and_say(n)

print(count_iter(n))
