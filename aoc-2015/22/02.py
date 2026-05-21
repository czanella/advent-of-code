import re


def magic_missile(state):
    if state['mana'] < 53:
        return None
    return {
        **state,
        'mana': state['mana'] - 53,
        'mana_spent': state['mana_spent'] + 53,
        'monster_hit': state['monster_hit'] - 4,
    }

def drain(state):
    if state['mana'] < 73:
        return None
    return {
        **state,
        'mana': state['mana'] - 73,
        'mana_spent': state['mana_spent'] + 73,
        'monster_hit': state['monster_hit'] - 2,
        'player_hit': state['player_hit'] + 2,
    }

def shield(state):
    if state['shield_rounds'] > 0 or state['mana'] < 113:
        return None
    return {
        **state,
        'mana': state['mana'] - 113,
        'mana_spent': state['mana_spent'] + 113,
        'shield_rounds': 6,
    }

def poison(state):
    if state['poison_rounds'] > 0 or state['mana'] < 173:
        return None
    return {
        **state,
        'mana': state['mana'] - 173,
        'mana_spent': state['mana_spent'] + 173,
        'poison_rounds': 6,
    }

def recharge(state):
    if state['recharge_rounds'] > 0 or state['mana'] < 229:
        return None
    return {
        **state,
        'mana': state['mana'] - 229,
        'mana_spent': state['mana_spent'] + 229,
        'recharge_rounds': 5,
    }

spells = (
    magic_missile,
    drain,
    shield,
    poison,
    recharge,
)

def apply_effects(state):
    result = dict(state)
    if result['shield_rounds'] > 0:
        result['player_armor'] = 7
        result['shield_rounds'] -= 1
    else:
        result['player_armor'] = 0

    if result['poison_rounds'] > 0:
        result['monster_hit'] -= 3
        result['poison_rounds'] -= 1

    if result['recharge_rounds'] > 0:
        result['mana'] += 101
        result['recharge_rounds'] -= 1

    return result


def monster_attack(state):
    result = dict(state)
    if result['monster_hit'] > 0:
        result['player_hit'] -= max(1, result['monster_damage'] - result['player_armor'])
        if result['player_hit'] <= 0:
            return None
    return result


def play_single_state(state):
    state = dict(state)
    state['player_hit'] -= 1
    if state['player_hit'] <= 0:
        return []

    # 1. Player's turn. Apply effects
    state = apply_effects(state)

    # 2. Check all spells the player can cast
    next_states = filter(
        lambda x: x is not None,
        map(
            lambda spell:spell(state),
            spells,
        ),
    )

    # 3. Monster's turn. Apply effects
    next_states = filter(
        lambda x: x is not None,
        map(apply_effects, next_states),
    )

    # 4. Monster attacks
    next_states = filter(
        lambda x: x is not None,
        map(monster_attack, next_states),
    )

    return next_states

def play_round(states):
    next_states = []
    for state in states:
        next_states += list(play_single_state(state))

    return next_states


input = open('./input.txt')
monster_hit, monster_damage = tuple(int(x) for x in re.findall(r'\d+', input.read()))
input.close()


states = [{
    'mana': 500,
    'player_hit': 50,
    'monster_hit': monster_hit,
    'monster_damage': monster_damage,
    'player_armor': 0,
    'shield_rounds': 0,
    'poison_rounds': 0,
    'recharge_rounds': 0,
    'mana_spent': 0,
}]

result = float('Inf')
while states:
    states = play_round(states)
    victories = [state for state in states if state['monster_hit'] <= 0]
    if victories:
        result = min(result, *map(lambda s:s['mana_spent'], victories))
    states = [state for state in states if state['monster_hit'] > 0]

print(result)
