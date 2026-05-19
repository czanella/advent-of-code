import sys

input = open('./input.txt')
target = int(input.read())
input.close()

number_of_houses = 10000000
presents = [0] * (number_of_houses + 1)

for elf in range(1,len(presents)):
    for i in range(1,51):
        if i * elf >= len(presents):
            break
        presents[i * elf] += elf * 11

for i, d in enumerate(presents):
    if d >= target:
        print(i)
        sys.exit(0)

print('We need more houses!')
