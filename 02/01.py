ROCK = 'ROCK'
PAPER = 'PAPER'
SCISSORS = 'SCISSORS'

move_dict = {
  'A': ROCK,
  'B': PAPER,
  'C': SCISSORS,
  'X': ROCK,
  'Y': PAPER,
  'Z': SCISSORS,
}

move_scores = {
  ROCK: 1,
  PAPER: 2,
  SCISSORS: 3,
}

wins = {(ROCK, SCISSORS), (SCISSORS, PAPER), (PAPER, ROCK)}

score = 0
for line in open(0):
  opponent, you = map(lambda x:move_dict[x], line.strip().split(' '))
  score += 6 if (you, opponent) in wins else 0 if (opponent, you) in wins else 3
  score += move_scores[you]

print(score)