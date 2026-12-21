import re
from fractions import Fraction
from collections import defaultdict

# Vector for easier operations with coordinates
class Vector(tuple):
    def __add__(self, other):
        return Vector(x + y for x,y in zip(self, other))

    def __sub__(self, other):
        return Vector(x - y for x,y in zip(self, other))

    def __mul__(self, other):
        if not isinstance(other, int) and not isinstance(other, float):
            raise ValueError('Vector can only be multiplied by numbers')
        return Vector(x * other for x in self)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __div__(self, other):
        if not isinstance(other, (int, float, Fraction)):
            raise ValueError('Vector can only be divided by numbers')
        return Vector(x / other for x in self)


# Represents an expression in a linear system of equations
class Expression:
    def __init__(self, variables, right_side):
        self.variables = variables
        self.right_side = right_side

    def variable_names(self):
        return set(self.variables)

    def __str__(self):
        return ' + '.join('*'.join((str(b), str(a))) for a, b in self.variables.items()) + ' = ' + str(self.right_side)


def parse_at(tokens):
    return Expression(
        {
            tokens[0]: Fraction(1),
        },
        Vector(Fraction(x) for x in tokens[-1].split(','))
    )

def parse_from(tokens):
    return Expression(
        {
            tokens[0]: Fraction(1),
            tokens[-1]: Fraction(-1),
        },
        Vector(Fraction(x) for x in tokens[2].split(','))
    )

def parse_between(tokens):
    return Expression(
        {
            tokens[-3]: Fraction(1, 2),
            tokens[-1]: Fraction(1, 2),
            tokens[0]: Fraction(-1),
        },
        Fraction(0),
    )

parsers = {
    'at': parse_at,
    'from': parse_from,
    'between': parse_between,
}

def parse_row(row):
    tokens = re.findall(r'\S+', row)
    for id, parser in parsers.items():
        if id in tokens:
            return parser(tokens)
    raise ValueError('Could not parse row', row)


# Parse all the expressions and organize them by variable
expressions = defaultdict(list)
expressions_list = []
for row in open('./input.txt'):
    exp = parse_row(row)
    expressions_list.append(exp)
    for variable in exp.variable_names():
        expressions[variable].append(exp)

# Find out which variables can be reached from X
reachable_variables = set()
queue = ['X']
visited_expressions = set()

while queue:
    current, queue = queue[0], queue[1:]
    if current in reachable_variables:
        continue
    reachable_variables.add(current)
    for expression in expressions[current]:
        if expression in visited_expressions:
            continue
        visited_expressions.add(expression)
        queue += expression.variable_names()

print(len(reachable_variables))
reachable_expressions = [exp for exp in expressions_list if any(v in reachable_variables for v in exp.variable_names())]
print(len(reachable_expressions))
