from collections import defaultdict

# Vector for easier operations with coordinates
class Vector(tuple):
    def __add__(self, other):
        return Vector(x+y for x,y in zip(self, other))

    def __sub__(self, other):
        return Vector(x-y for x,y in zip(self, other))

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

    def eval_rule(self, bag_of_rules):
        raise ValueError('eval_rule must be overriden')

    def invert_rule(self):
        return ()

    def dependencies(self):
        return ()


class AtRule(ItemRule):
    def __init__(self, item, position):
        super().__init__(item)
        self.position = position

    def eval_rule(self, bag_of_rules):
        return self.position


class FromRule(ItemRule):
    def __init__(self, item, other_item, vector):
        super().__init__(item)
        self.other_item = other_item
        self.vector = vector

    def eval_rule(self, bag_of_rules):
        other_vector = bag_of_rules.eval(self.other_item)
        return self.vector + other_vector

    def invert_rule(self):
        return (FromRule(self.other_item, self.item, self.vector * -1),)

    def dependencies(self):
        return (self.other_item,)


class BetweenRule(ItemRule):
    def __init__(self, item, first_item, second_item):
        super().__init__(item)
        self.first_item = first_item
        self.second_item = second_item

    def eval_rule(self, bag_of_rules):
        return (bag_of_rules.eval(self.first_item) + bag_of_rules.eval(self.second_item)) // 2

    def invert_rule(self):
        return (
            StepRule(self.first_item, self.second_item, self.item),
            StepRule(self.second_item, self.first_item, self.item),
        )

    def dependencies(self):
        return (self.first_item, self.second_item)


class StepRule(ItemRule):
    def __init__(self, item, first_item, second_item):
        super().__init__(item)
        self.first_item = first_item
        self.second_item = second_item

    def eval_rule(self, bag_of_rules):
        pa = bag_of_rules.eval(self.first_item)
        pb = bag_of_rules.eval(self.second_item)
        return pb + (pb - pa)

    def invert_rule(self):
        return (BetweenRule(self.second_item, self.item, self.first_item),)

    def dependencies(self):
        return (self.first_item, self.second_item)


# A bag to hold all the rules and make it easier
class BagOfRules:
    def __init__(self):
        self.rules = defaultdict(list)
        self.cache = {}
        self.visited = set()

    def add(self, rule):
        self.rules[rule.item].append(rule)

    def eval(self, rule_id):
        if rule_id in self.cache:
            return self.cache[rule_id]

        rules = self.rules[rule_id]
        found_rule = None
        for rule in rules:
            if any(dependency in self.visited for dependency in rule.dependencies()):
                continue
            found_rule = rule
            break
        if not found_rule:
            raise ValueError(f'Wait, what? No valid rule for rule_id {rule_id}')
        self.visited.add(rule_id)

        result = found_rule.eval_rule(self)
        self.cache[rule_id] = result
        return result
        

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


# Build the bag_of_rules
bag_of_rules = BagOfRules()
for row in open('./input.txt'):
    rule = parse_row(row)
    bag_of_rules.add(rule)

incomplete_rules = []
for rule_list in bag_of_rules.rules.values():
    for rule in rule_list:
        for dependency in rule.dependencies():
            if dependency not in bag_of_rules.rules:
                incomplete_rules += rule.invert_rule()

for rule in incomplete_rules:
    bag_of_rules.add(rule)

print(bag_of_rules.eval('X'))
