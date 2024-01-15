import re
import sys


def parse_int_list(n):
  return map(int, re.findall(r'\d+', n))

def parse_card(card):
  _, all_numbers = card.split(':')
  winning, numbers = all_numbers.split('|')
  winning = set(parse_int_list(winning))
  numbers = set(parse_int_list(numbers))

  return len(winning & numbers)

cards = list(sys.stdin)

card_count = [1] * len(cards)

for i, card in enumerate(cards):
  winning = parse_card(card)
  for j in range(i + 1, i + 1 + winning):
    card_count[j] += card_count[i]

print(sum(card_count))
