from itertools import chain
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

    def __floordiv__(self, other):
        if not isinstance(other, int) and not isinstance(other, float):
            raise ValueError('Vector can only be divided by numbers')
        return Vector(x // other for x in self)


# One class for each type of instruction
class ItemRule:
    def __init__(self, item_id):
        self.item_id = item_id

    def eval_rule(self, node_values):
        raise ValueError('eval_rule must be overriden')

    def invert_rule(self):
        return ()

    def dependencies(self):
        return ()


class AtRule(ItemRule):
    def __init__(self, item_id, position):
        super().__init__(item_id)
        self.position = position

    def eval_rule(self, node_values):
        return self.position


class FromRule(ItemRule):
    def __init__(self, item_id, other_item_id, vector):
        super().__init__(item_id)
        self.other_item_id = other_item_id
        self.vector = vector

    def eval_rule(self, node_values):
        other_item_position = node_values[self.other_item_id]
        return self.vector + other_item_position

    def invert_rule(self):
        return (FromRule(self.other_item_id, self.item_id, self.vector * -1),)

    def dependencies(self):
        return (self.other_item_id,)


class BetweenRule(ItemRule):
    def __init__(self, item_id, first_item_id, second_item_id):
        super().__init__(item_id)
        self.first_item_id = first_item_id
        self.second_item_id = second_item_id

    def eval_rule(self, node_values):
        first_position = node_values[self.first_item_id]
        second_position = node_values[self.second_item_id]
        return (first_position + second_position) // 2

    def invert_rule(self):
        return (
            StepRule(self.first_item_id, self.second_item_id, self.item_id),
            StepRule(self.second_item_id, self.first_item_id, self.item_id),
        )

    def dependencies(self):
        return (self.first_item_id, self.second_item_id)


class StepRule(ItemRule):
    def __init__(self, item_id, first_item_id, second_item_id):
        super().__init__(item_id)
        self.first_item_id = first_item_id
        self.second_item_id = second_item_id

    def eval_rule(self, node_values):
        first_position = node_values[self.first_item_id]
        second_position = node_values[self.second_item_id]
        return second_position + (second_position - first_position)

    def invert_rule(self):
        return (
            BetweenRule(self.second_item_id, self.item_id, self.first_item_id),
            StepRule(self.first_item_id, self.item_id, self.second_item_id),
        )

    def dependencies(self):
        return (self.first_item_id, self.second_item_id)


# One parser for each type of rule
def parse_at_rule(tokens):
    return AtRule(tokens[0], Vector(int(x) for x in tokens[3].split(',')))

def parse_from_rule(tokens):
    return FromRule(tokens[0], tokens[-1], Vector(int(x) for x in tokens[2].split(',')))

def parse_between_rule(tokens):
    return BetweenRule(tokens[0], tokens[3], tokens[5])


parsers = {
    'at': parse_at_rule,
    'from': parse_from_rule,
    'between': parse_between_rule,
}


def parse_row(row):
    tokens = row.strip().split(' ')
    for rule_type, parser in parsers.items():
        if rule_type in tokens:
            return parser(tokens)
    raise ValueError('Row with unknown rule: ', row)



# Parse the rules
rules_list = []
for row in open('./input.txt'):
    rule = parse_row(row)
    rules_list.append(rule)
    for sub_rule in rule.invert_rule():
        rules_list.append(sub_rule)


# Main cycle. Each loop evaluates rules that can be evaluated
results = {}
rules = []
unsolved_rules = list(rules_list)
while len(rules) != len(unsolved_rules):
    rules = unsolved_rules
    unsolved_rules = []
    for rule in rules:
        if rule.item_id in results:
            continue
        if any((dependency not in results) for dependency in rule.dependencies()):
            unsolved_rules.append(rule)
        else:
            results[rule.item_id] = rule.eval_rule(results)

print(results['X'])
