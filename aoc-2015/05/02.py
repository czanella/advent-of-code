from itertools import pairwise

def has_repeated_pair(s):
    pairs = {}
    for i, pair in enumerate(pairwise(s)):
        if pair not in pairs:
            pairs[pair] = i
        elif pairs[pair] < i - 1:
            return True
    return False

def has_sandwich(s):
    for i in range(len(s) - 2):
        if s[i] == s[i+2]:
            return True
    return False

def is_nice_string(s):
    return all(f(s) for f in (has_repeated_pair, has_sandwich))

result = 0
for row in open('./input.txt'):
    if is_nice_string(row):
        result += 1

print(result)
