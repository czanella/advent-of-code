for row in open('./input.txt'):
    floor = 0
    for i, x in enumerate(row):
        floor += 1 if x == '(' else -1
        if floor == -1:
            print(i + 1)
            break
