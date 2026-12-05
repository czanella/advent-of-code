from itertools import product
import re

APPEND_RE = r'\[(\d+)\]'
def append(n, a):
    return 10 * n + a

MULTIPLY_RE = r'\[\*(\d+)\]'
def multiply(n, a):
    return n * a

DIVIDE_RE = r'\[\/(\d+)\]'
def divide(n, a):
    return n // a

REPLACE_RE = r'\[(\d+)->(\d+)\]'
def replace(n, a, b):
    return int(str(n).replace(str(a), str(b)))

OCT_RE = r'\[oct\]'
def oct(n):
    buffer = []
    while n:
        buffer.append(n % 8)
        n //= 8
    result = 0
    for d in reversed(buffer):
        result = result * 10 + d
    return result

BKSP_RE = r'\[bksp\]'
def bksp(n):
    return n // 10

button_types = {
    APPEND_RE: append,
    MULTIPLY_RE: multiply,
    DIVIDE_RE: divide,
    REPLACE_RE: replace,
    OCT_RE: oct,
    BKSP_RE: bksp,
}

def press_button(n, button):
    for button_type, operation in button_types.items():
        m = re.fullmatch(button_type, button)
        if m:
            return operation(n, *map(int, m.groups()))
    return n

def press_buttons(buttons):
    n = 0
    for button in buttons:
        n = press_button(n, button)
    return n

with open('./input.txt') as f:
    panel = f.readline().strip().split(' ')

result = set()
for sequence in product(panel, repeat=3):
    result.add(press_buttons(sequence))
print(sum(result))
