import re
import sys

numbers = re.compile(r'\d')
number_names = re.compile(r'(one|two|three|four|five|six|seven|eight|nine|0|1|2|3|4|5|6|7|8|9)')

digits = {
  'one': '1',
  'two': '2',
  'three': '3',
  'four': '4',
  'five': '5',
  'six': '6',
  'seven': '7',
  'eight': '8',
  'nine': '9',
}

def process_entry(s):
  result = []
  for i in range(len(s)):
    if match := number_names.match(s[i:]):
      result.append(match.group())

  return int(
    (digits[result[0]] if result[0] in digits else result[0]) +
    (digits[result[-1]] if result[-1] in digits else result[-1])
  )

print(
  sum(
    map(
      process_entry,
      sys.stdin,
    ),
  ),
)