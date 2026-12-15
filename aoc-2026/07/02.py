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
    def __init__(self, item_id):
        self.item_id = item_id

    def eval_rule(self, graph, visited):
        raise ValueError('eval_rule must be overriden')

    def invert_rule(self):
        return ()


class AtRule(ItemRule):
    def __init__(self, item_id, position):
        super().__init__(item_id)
        self.position = position

    def eval_rule(self, graph, visited):
        return self.position


class FromRule(ItemRule):
    def __init__(self, item_id, other_item_id, vector):
        super().__init__(item_id)
        self.other_item_id = other_item_id
        self.vector = vector

    def eval_rule(self, graph, visited):
        other_item_position = graph.eval(self.other_item_id, visited)
        return None if other_item_position is None else self.vector + other_item_position

    def invert_rule(self):
        return (FromRule(self.other_item_id, self.item_id, self.vector * -1),)


class BetweenRule(ItemRule):
    def __init__(self, item_id, first_item_id, second_item_id):
        super().__init__(item_id)
        self.first_item_id = first_item_id
        self.second_item_id = second_item_id

    def eval_rule(self, graph, visited):
        first_position = graph.eval(self.first_item_id, visited)
        if first_position is None:
            return None
        second_position = graph.eval(self.second_item_id, visited)
        if second_position is None:
            return None
        return (first_position + second_position) // 2

    def invert_rule(self):
        return (
            StepRule(self.first_item_id, self.second_item_id, self.item_id),
            StepRule(self.second_item_id, self.first_item_id, self.item_id),
        )


class StepRule(ItemRule):
    def __init__(self, item_id, first_item_id, second_item_id):
        super().__init__(item_id)
        self.first_item_id = first_item_id
        self.second_item_id = second_item_id

    def eval_rule(self, graph, visited):
        first_position = graph.eval(self.first_item_id, visited)
        if first_position is None:
            return None
        second_position = graph.eval(self.second_item_id, visited)
        if second_position is None:
            return None
        return second_position + (second_position - first_position)

    def invert_rule(self):
        return (
            BetweenRule(self.second_item_id, self.item_id, self.first_item_id),
            StepRule(self.first_item_id, self.item_id, self.second_item_id),
        )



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


# Graph class where each item id is a node and its children are rules connecting to other items
class Graph:
    def __init__(self):
        self.nodes = defaultdict(list)
        self.cache = {}

    def add(self, rule):
        self.nodes[rule.item_id].append(rule)

    def eval(self, item_id, visited=None):
        if item_id in self.cache:
            return self.cache[item_id]
        if visited is None:
            visited = []
        if item_id in visited:
            return None
        visited.append(item_id)
        result = None
        for rule in self.nodes[item_id]:
            candidate = rule.eval_rule(self, visited)
            if candidate is not None:
                result = candidate
                break
        if result is not None:
            self.cache[item_id] = result
        assert visited.pop() == item_id, f'Wait, what? {item_id}'
        return result


# Build the graph
graph = Graph()
for row in open('./input.txt'):
    rule = parse_row(row)
    graph.add(rule)
    for sub_rule in rule.invert_rule():
        graph.add(sub_rule)

print(graph.eval('X'))
