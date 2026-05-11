from itertools import pairwise

VOWELS = set('aeiou')

def has_three_vowels(s):
    count = 0
    for c in s:
        if c in VOWELS:
            count += 1
            if count == 3:
                return True
    return False

def has_repeated_letters(s):
    return any(map(lambda x:x[0] == x[1], pairwise(s)))

BAD_STRINGS = ('ab', 'cd', 'pq', 'xy')

def no_bad_string(s):
    return all(x not in s for x in BAD_STRINGS)

def is_nice_string(s):
    return all(f(s) for f in (has_three_vowels, has_repeated_letters, no_bad_string))

result = 0
for row in open('./input.txt'):
    if is_nice_string(row):
        result += 1

print(result)
