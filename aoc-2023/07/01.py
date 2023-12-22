import sys

STRENGTH = {
  '2': 2,
  '3': 3,
  '4': 4,
  '5': 5,
  '6': 6,
  '7': 7,
  '8': 8,
  '9': 9,
  'T': 10,
  'J': 11,
  'Q': 12,
  'K': 13,
  'A': 14,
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