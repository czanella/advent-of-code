def encoded_size(s):
    return sum(2 if c in {'"', '\\'} else 1 for c in s) + 2

print(sum(encoded_size(row.strip()) - len(row.strip()) for row in open('./input.txt')))
