# Vector for easier operations with coordinates
class Vector(tuple):
    def __add__(self, other):
        return Vector(x+y for x,y in zip(self, other))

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
    def __init__(self, item):
        self.item = item

    def eval_rule(self, bag_of_items):
        raise ValueError('eval_rule must be overriden')

    def invert_rule(self, target_item=None):
        raise ValueError('invert_rule must be overriden')


class AtRule(ItemRule):
    def __init__(self, item, position):
        super().__init__(item)
        self.position = position

    def eval_rule(self, bag_of_items):
        return self.position

    def invert_rule(self, target_item=None):
        return AtRule(self.item, self.position)


class FromRule(ItemRule):
    def __init__(self, item, other_item, vector):
        super().__init__(item)
        self.other_item = other_item
        self.vector = vector

    def eval_rule(self, bag_of_items):
        return self.vector + bag_of_items[self.other_item].eval_rule(bag_of_items)

    def invert_rule(self, target_item=None):
        return FromRule(self.other_item, self.item, self.vector * -1)


class BetweenRule(ItemRule):
    def __init__(self, item, first_item, second_item):
        super().__init__(item)
        self.first_item = first_item
        self.second_item = second_item

    def eval_rule(self, bag_of_items):
        return (bag_of_items[self.first_item].eval_rule(bag_of_items) + bag_of_items[self.second_item].eval_rule(bag_of_items)) // 2

    def invert_rule(self, target_item=None):
        return self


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
    tokens = row.split(' ')
    for rule_type, parser in parsers.items():
        if rule_type in tokens:
            return parser(tokens)
    raise ValueError('Row with unknown rule: ', row)


# Parses the input
input_items = {}
for row in open('./input.txt'):
    rule = parse_row(row.strip())
    input_items[rule.item] = rule

print(input_items['SHOVEL'].eval_rule(input_items))
