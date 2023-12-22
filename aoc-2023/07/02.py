import sys
from collections import defaultdict

STRENGTH = {
  'J': 1,
  '2': 2,
  '3': 3,
  '4': 4,
  '5': 5,
  '6': 6,
  '7': 7,
  '8': 8,
  '9': 9,
  'T': 10,
  'Q': 11,
  'K': 12,
  'A': 13,
}

def check_hand(h, hand_pattern, score):
  h_dict = defaultdict(lambda:0)
  for c in h:
    h_dict[c] += 1
  j = h_dict['J']
  del h_dict['J']

  h_values = sorted(h_dict.values())
  combinations = []
  if j > 0:
    combinations.append(sorted(h_values + [j]))
    for i in range(len(h_values)):
      new_combination = [*h_values]
      new_combination[i] += j
      combinations.append(sorted(new_combination))
  else:
    combinations = [h_values]
  return score if any(map(lambda c:c == hand_pattern, combinations)) else 0

def five_of_a_kind(h):
  return check_hand(h, [5], 6)

def four_of_a_kind(h):
  return check_hand(h, [1, 4], 5)

def full_house(h):
  return check_hand(h, [2, 3], 4)

def three_of_a_kind(h):
  return check_hand(h, [1, 1, 3], 3)

def two_pair(h):
  return check_hand(h, [1, 2, 2], 2)

def one_pair(h):
  return check_hand(h, [1, 1, 1, 2], 1)

HAND_TYPES = [
  five_of_a_kind,
  four_of_a_kind,
  full_house,
  three_of_a_kind,
  two_pair,
  one_pair,
]


def hand_score(h):
  return max(map(lambda ht:ht(h), HAND_TYPES))

def hand_rank(h):
  return (hand_score(h), *map(lambda c:STRENGTH[c], h))

print(
  sum(
    map(
      lambda x: (x[0] + 1) * int(x[1][1]),
      enumerate(
        sorted(
          map(lambda l:l.strip().split(' '), sys.stdin),
          key=lambda l:hand_rank(l[0]),
        ),
      ),
    )
  ),
)
