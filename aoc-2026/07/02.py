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
        if not isinstance(other, (int, float, Fraction)):
            raise ValueError('Vector can only be multiplied by numbers')
        return Vector(x * other for x in self)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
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

    def apply_value(self, variable, value):
        if variable not in self.variables:
            return
        self.right_side -= self.variables[variable] * value
        del self.variables[variable]

    def __bool__(self):
        return bool(self.variables)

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
        Vector((Fraction(0), Fraction(0))),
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
expressions = defaultdict(set)
expressions_list = []
for row in open('./input.txt'):
    exp = parse_row(row)
    expressions_list.append(exp)
    for variable in exp.variable_names():
        expressions[variable].add(exp)

# Find out which variables can be reached from X
def find_reachable_variables(expressions, start):
    reachable_variables = set()
    queue = [start]
    reachable_expressions = set()

    while queue:
        current, queue = queue[0], queue[1:]
        if current in reachable_variables:
            continue
        reachable_variables.add(current)
        for expression in expressions[current]:
            if expression in reachable_expressions:
                continue
            reachable_expressions.add(expression)
            queue += expression.variable_names()

    return reachable_variables


x_variables = find_reachable_variables(expressions, 'X')
expressions = {v:e for v,e in expressions.items() if v in x_variables}
expressions_list = [e for e in expressions_list if e.variable_names() & x_variables]

# On each loop, the expressions with a single variable are evaluated and applied to other expressions
results = {}
single_expressions = set(exp for exp in expressions_list if len(exp.variables) == 1)
print(len(expressions))
while single_expressions:
    for single_var in single_expressions:
        var = list(single_var.variable_names())[0]
        value = single_var.right_side / single_var.variables[var]
        for exp in list(expressions[var]):
            exp.apply_value(var, value)
            if not exp:
                expressions[var].remove(exp)
        results[var] = value
        del expressions[var]
    expressions_list = list(exp for exp in expressions_list if exp)
    single_expressions = set(exp for exp in expressions_list if len(exp.variables) == 1)

print(len(expressions))
