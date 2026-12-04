def has_single_letter(s):
    found_letter = None
    for c in s:
        if c != '?':
            if found_letter != None and found_letter != c:
                return False
            found_letter = c
    return True


def jump_letters(s, start, step):
    for i in range(start, len(s), step):
        yield s[i]


def letter_blocks(s, step):
    for i in range(step):
        yield jump_letters(s, i, step)


def test_instruction_size(s, size):
    return all(has_single_letter(b) for b in letter_blocks(s, size))


def min_instruction(s):
    for i in range(1, len(s)):
        if test_instruction_size(s, i):
            return i
    return len(s)


barcode = ''.join(line.strip() for line in open('./input.txt').readlines())
print(min_instruction(barcode.strip()))
