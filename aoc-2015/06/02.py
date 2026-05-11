import re

lights = [[0] * 1000 for _ in range(1000)]

def turn_on(r1, c1, r2, c2):
    for row in range(r1, r2 + 1):
        for col in range(c1, c2 + 1):
            lights[row][col] += 1

def turn_off(r1, c1, r2, c2):
    for row in range(r1, r2 + 1):
        for col in range(c1, c2 + 1):
            lights[row][col] = max(0, lights[row][col] - 1)

def toggle(r1, c1, r2, c2):
    for row in range(r1, r2 + 1):
        for col in range(c1, c2 + 1):
            lights[row][col] += 2

num = re.compile(r'\d+')
for row in open('./input.txt'):
    r1, c1, r2, c2 = map(int, num.findall(row))
    op = toggle
    if row.startswith('turn on'):
        op = turn_on
    elif row.startswith('turn off'):
        op = turn_off
    op(r1, c1, r2, c2)

print(sum(sum(row) for row in lights))
