import re
from math import ceil
from functools import reduce
from itertools import combinations, product

class Vector(tuple):
    def __add__(self, other):
        return Vector(x + y for x, y in zip(self, other))

    def __radd__(self, other):
        return self.__add__(other)


def player_wins(player, monster):
    p_hit, p_damage, p_armor = player
    m_hit, m_damage, m_armor = monster
    p_attacks_to_win = ceil(m_hit / max(1, p_damage - m_armor))
    m_attacks_to_win = ceil(p_hit / max(1, m_damage - p_armor))

    return p_attacks_to_win <= m_attacks_to_win


def sum_all(items):
    return reduce(lambda x,y: x + y, items)


input = open('./input.txt')
monster = Vector(int(x) for x in re.findall(r'\d+', input.read()))
input.close()

weapons = (
    Vector((8, 4, 0)),
    Vector((10, 5, 0)),
    Vector((25, 6, 0)),
    Vector((40, 7, 0)),
    Vector((74, 8, 0)),
)

armors = (
    Vector((13, 0, 1)),
    Vector((31, 0, 2)),
    Vector((53, 0, 3)),
    Vector((75, 0, 4)),
    Vector((102, 0, 5)),
)

rings = (
    Vector((25, 1, 0)),
    Vector((50, 2, 0)),
    Vector((100, 3, 0)),
    Vector((20, 0, 1)),
    Vector((40, 0, 2)),
    Vector((80, 0, 3)),
)

player_hit = 100

weapons_options = tuple(sum_all(tuple(combinations(weapons, n)) for n in range(1, 2)))
armors_options = tuple(sum_all(tuple(combinations(armors, n)) for n in range(0, 2)))
rings_options = tuple(sum_all(tuple(combinations(rings, n)) for n in range(0, 3)))

result = float('Inf')
for my_weapons, my_armors, my_rings in product(weapons_options, armors_options, rings_options):
    cost, damage, armor = sum_all(my_weapons + my_armors + my_rings)
    if player_wins((player_hit, damage, armor), monster) and cost < result:
        result = cost

print(result)
