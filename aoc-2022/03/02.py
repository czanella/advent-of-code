alpha = 'abcdefghijklmnopqrstuvwxyz'
alpha = alpha + alpha.upper()

priorities = { letter: i + 1 for (i, letter) in enumerate(alpha) }

def compute_score(r1, r2, r3):
  s1 = set(r1)
  s2 = set(r2)
  s3 = set(r3)

  return priorities[(s1 & s2 & s3).pop()]

group = []
score = 0
for line in open(0):
  group.append(line.strip())
  if len(group) == 3:
    score += compute_score(*group)
    group = []

print(score)