ROCK = 'ROCK'
PAPER = 'PAPER'
SCISSORS = 'SCISSORS'

move_dict = {
  'A': ROCK,
  'B': PAPER,
  'C': SCISSORS,
}

move_scores = {
  ROCK: 1,
  PAPER: 2,
  SCISSORS: 3,
}

lose = {
  ROCK: SCISSORS,
  SCISSORS: PAPER,
  PAPER: ROCK,
}

draw = { v: v for v in lose.keys() }

win = { v: k for (k,v) in lose.items() }

strategies = {
  'X': lose,
  'Y': draw,
  'Z': win,
}

outcome_scores = {
  'X': 0,
  'Y': 3,
  'Z': 6,
}

score = 0
for line in open(0):
  opponent, strategy = line.strip().split(' ')
  opponent_move = move_dict[opponent]
  your_move = strategies[strategy][opponent_move]
  score += outcome_scores[strategy] + move_scores[your_move]

print(score)