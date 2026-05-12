from itertools import combinations_with_replacement, pairwise
from functools import reduce
import re

class Vector(tuple):
    def __add__(self, other):
        return Vector((x + y for x, y in zip(self, other)))
    def __radd__(self, other):
        return self.__add__(other)
    def __mul__(self, value):
        if not isinstance(value, int):
            raise ValueError('Can only multiply Vector with int')
        return Vector((value * x for x in self))
    def __rmul__(self, value):
        return self.__mul__(value)


def sum_iter(iter):
    return reduce(lambda a,b: a + b, iter)


def prod(iter):
    return reduce(lambda a,b: a * b, iter)


number_re = re.compile(r'-?\d+')

def parse_row(r):
    return Vector(int(n) for n in number_re.findall(r))

ingredients = [parse_row(row) for row in open('./input.txt')]

result = 0
for amounts in combinations_with_replacement(range(100 + 1), len(ingredients) - 1):
    ingredient_amounts = tuple(b - a for a, b in pairwise((0,) + amounts + (100,)))
    total_amounts = sum_iter(ia * i for ia, i in zip(ingredient_amounts, ingredients))
    if total_amounts[-1] == 500:
        result = max(result, prod(max(ta, 0) for ta in total_amounts[:-1]))

print(result)
