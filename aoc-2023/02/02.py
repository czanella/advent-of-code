import re
import sys

GAME = re.compile(r'Game (\d+)')
COLORS = (
  re.compile(r'(\d+) red'),
  re.compile(r'(\d+) green'),
  re.compile(r'(\d+) blue'),
)

def parse_color(session):
  def inner(color):
    match = color.search(session)

    if match:
      return int(match.group(1))

    return 0

  return inner

def parse_session(session):
  return map(
    parse_color(session),
    COLORS,
  )

def parse_row(row):
  id, sessions = row.split(':')
  sessions = sessions.split(';')

  id = int(GAME.search(id).group(1))
  max_red = 0
  max_green = 0
  max_blue = 0

  for session in sessions:
    red, green, blue = parse_session(session)
    max_red = max(red, max_red)
    max_green = max(green, max_green)
    max_blue = max(blue, max_blue)

  return max_red * max_green * max_blue

print(
  sum(
    map(
      parse_row,
      sys.stdin,
    )
  )
)
