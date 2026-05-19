import sys

input = open('./input.txt')
target = int(input.read()) // 10
input.close()

number_of_houses = 1000000
presents = [list() for _ in range(number_of_houses + 1)]

top = 0
for elf in range(1,len(presents)):
    for i in range(elf, len(presents), elf):
        presents[i].append(elf)

for i, d in enumerate(presents):
    if sum(d) >= target:
        print(i)
        sys.exit(0)

print('We need more houses!', top)
