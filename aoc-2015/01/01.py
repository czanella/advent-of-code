for row in open('./input.txt'):
    print(sum(1 if c == '(' else -1 for c in row))
