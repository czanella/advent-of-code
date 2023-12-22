import sys

STRENGTH = {
  '2': 0,
  '3': 1,
  '4': 2,
  '5': 3,
  '6': 4,
  '7': 5,
  '8': 6,
  '9': 7,
  'J': 8,
  'Q': 9,
  'K': 10,
  'A': 11,
}

def five_of_a_kind(h):
  return 6 if h[0] == h[1] and \
    h[1] == h[2] and \
    h[2] == h[3] and \
    h[3] == h[4] \
    else 0

def four_of_a_kind(h):
  return 5 if h[1] == h[2] and \
    h[2] == h[3] and \
    (h[0] == h[1] or h[3] == h[4]) \
    else 0

def full_house(h):
  return 4 if h[0] == h[1] and \
    h[3] == h[4] and \
    (h[1] == h[2] or h[2] == h[3]) \
    else 0

def three_of_a_kind(h):
  return 3 if \
  (h[0] == h[1] and h[1] == h[2]) or \
  (h[1] == h[2] and h[2] == h[3]) or \
  (h[2] == h[3] and h[3] == h[4]) \
  else 0

def two_pair(h):
  return 2 if \
  (h[0] == h[1] and h[2] == h[3]) or \
  (h[0] == h[1] and h[3] == h[4]) or \
  (h[1] == h[2] and h[3] == h[4]) \
  else 0

def one_pair(h):
  return 1 if \
  (h[0] == h[1]) or \
  (h[1] == h[2]) or \
  (h[2] == h[3]) or \
  (h[3] == h[4]) \
  else 0

HAND_TYPES = [
  five_of_a_kind,
  four_of_a_kind,
  full_house,
  three_of_a_kind,
  two_pair,
  one_pair,
]

def hand_score(h):
  h = sorted(h)
  return max(map(lambda ht:ht(h), HAND_TYPES))

for line in sys.stdin:
  hand, score = line.split(' ')
  print(hand)
  print(hand_score(hand))
