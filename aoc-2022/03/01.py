alpha = 'abcdefghijklmnopqrstuvwxyz'
alpha = alpha + alpha.upper()

priorities = { letter: i + 1 for (i, letter) in enumerate(alpha) }

def compute_score(rucksack):
  half1 = set(rucksack[:len(rucksack) // 2])
  half2 = set(rucksack[len(rucksack) // 2:])

  return priorities[(half1 & half2).pop()]

print(sum(compute_score(line.strip()) for line in open(0)))