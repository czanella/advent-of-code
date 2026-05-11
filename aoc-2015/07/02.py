wires = {}

ops = {
    'AND': lambda a, b: a & b,
    'OR': lambda a, b: a | b,
    'LSHIFT': lambda a, b: a << b,
    'RSHIFT': lambda a, b: a >> b,
    'NOT': lambda a: 65535 - a,
    'NOOP': lambda x: x,
}

def try_parse_number(s):
    result = s
    try:
        result = int(s)
    except:
        pass
    return result

for row in open('./input.txt'):
    tokens = row.strip().split(' ')
    if tokens[0] == 'NOT':
        wires[tokens[-1]] = ('NOT', try_parse_number(tokens[1]))
    elif tokens[1] in ops:
        wires[tokens[-1]] = (
            tokens[1],
            try_parse_number(tokens[0]),
            try_parse_number(tokens[2]),
        )
    else:
        wires[tokens[-1]] = ('NOOP', try_parse_number(tokens[0]))

values = {}

def eval_wire(w):
    if w in values:
        return values[w]
    if isinstance(w, int):
        return w
    f, *params = wires[w]
    params = list(map(eval_wire, params))
    values[w] = ops[f](*params)
    return values[w]

first_loop = eval_wire('a')
wires['b'] = ('NOOP', first_loop)
values = {}

print(eval_wire('a'))

