def parse_at(tokens):
    return (tokens[0], 'at', *map(int, tokens[3].split(',')))

def parse_from(tokens):
    return (tokens[0], 'from', tokens[4], *map(int, tokens[2].split(',')))

def parse_between(tokens):
    return (tokens[0], 'between', tokens[3], tokens[5])

parsers = {
    'at': parse_at,
    'from': parse_from,
    'between': parse_between,
}

def parse_row(row):
    tokens = row.strip().split(' ')
    for parser_type, parser in parsers.items():
        if parser_type in tokens:
            return parser(tokens)
    return ()

with open('./input.txt') as input:
    instructions = { item:params for item, *params in map(parse_row, input) }


def find_item(item):
    item_type, *params = instructions[item]
    if item_type == 'at':
        return params
    if item_type == 'from':
        other_position = find_item(params[0])
        return (params[1] + other_position[0], params[2] + other_position[1])
    if item_type == 'between':
        other_1 = find_item(params[0])
        other_2 = find_item(params[1])
        return (
            (other_1[0] + other_2[0]) // 2,
            (other_1[1] + other_2[1]) // 2,
        )
    raise ValueError('Unknown type: ' + item_type)

print(find_item('SHOVEL'))
