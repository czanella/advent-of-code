import json

def get_numbers(d):
    if isinstance(d, dict) and "red" not in (v := d.values()):
        for n in v:
            yield from get_numbers(n)
    elif isinstance(d, list):
        for n in d:
            yield from get_numbers(n)
    elif isinstance(d, int):
        yield d

input = open('./input.txt')
data = json.loads(input.read())
input.close

print(sum(get_numbers(data)))
