import re

item_re = re.compile(r'[a-z]+.*?\d+')

def parse_aunt(row):
    result = {}
    for item in item_re.findall(row[row.index(':')+1:]):
        item_name, item_count = item.split(': ')
        result[item_name] = int(item_count)
    return result

aunts = [parse_aunt(row) for row in open('./input.txt')]

clue = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

def match_aunt(clue, aunt):
    for item in aunt:
        if item in {'cats', 'trees'} and aunt[item] <= clue[item]:
            return False
        if item in {'pomeranians', 'goldfish'} and aunt[item] >= clue[item]:
            return False
        if item not in {'cats', 'trees', 'pomeranians', 'goldfish'} and aunt[item] != clue[item]:
            return False
    return True

for i, aunt in filter(lambda a:match_aunt(clue, a[1]), enumerate(aunts)):
    print(i + 1, aunt)
