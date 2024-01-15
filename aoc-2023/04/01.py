import re
import sys


def parse_int_list(n):
  return map(int, re.split('\W+', n.strip()))

def parse_card(card):
  _, all_numbers = card.split(':')
  winning, numbers = all_numbers.split('|')
  winning = set(parse_int_list(winning))
  numbers = set(parse_int_list(numbers))

  winning_count = len(winning & numbers)
  result = 0 if winning_count == 0 else (2 ** (winning_count - 1))
  return result

print(
  sum(
    map(
      parse_card,
      sys.stdin,
    ),
  ),
)
