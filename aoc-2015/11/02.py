from itertools import pairwise

def increase_string(s):
    chars = list(s)
    carry = 1
    i = len(s) - 1
    while carry and i >= 0:
        if chars[i] == 'z':
            chars[i] = 'a'
            carry = 1
        else:
            chars[i] = chr(ord(chars[i]) + carry)
            carry = 0
        i -= 1
    return ''.join(chars)


def has_increasing_three(s):
    for i in range(len(s) - 2):
        a, b, c = map(ord, s[i:i + 3])
        if b - a == 1 and c - b == 1:
            return True
    return False


def has_forbidden_letters(s):
    return bool(set(s) & set('iol'))


def has_two_pairs(s):
    pairs = set()
    for a, b in pairwise(s):
        if a == b:
            if (a,b) not in pairs and pairs:
                return True
            pairs.add((a,b))
    return False


def is_good_password(s):
    return all((
        has_increasing_three(s),
        not has_forbidden_letters(s),
        has_two_pairs(s),
    ))

input = open('./input.txt')
p = increase_string(input.read().strip())
input.close()

while not is_good_password(p):
    p = increase_string(p)

p = increase_string(p)

while not is_good_password(p):
    p = increase_string(p)

print(p)
