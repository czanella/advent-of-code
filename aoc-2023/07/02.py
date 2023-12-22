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

def dict_input(f):
  def inner(h):
    h_dict = defaultdict(lambda:0)
    for c in h:
      h_dict[c] += 1
    j = h_dict['J']
    del h_dict['J']

    return f(sorted(h_dict.values()), j)
  return inner

@dict_input
def five_of_a_kind(h_values, j):
  return 6 if len(h_values) == 0 or h_values[0] + j == 5 else 0

print(five_of_a_kind('QJJQJ'))

# print(
#   sum(
#     map(
#       lambda x: (x[0] + 1) * int(x[1][1]),
#       enumerate(
#         sorted(
#           map(lambda l:l.strip().split(' '), sys.stdin),
#           key=lambda l:hand_rank(l[0]),
#         ),
#       ),
#     )
#   ),
# )