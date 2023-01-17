def parse_assignment(a):
  return list(
    map(
      lambda x: tuple(map(int, x.split('-'))),
      a.split(',')
    )
  )

def check_pair(e1, e2):
  return e1[0] <= e2[0] and e1[1] >= e2[0] or \
    e1[0] <= e2[1] and e1[1] >= e2[1] or \
    e2[0] <= e1[0] and e2[1] >= e1[0] or \
    e2[0] <= e1[1] and e2[1] >= e1[1]

score = 0
for line in open(0):
  if check_pair(*parse_assignment(line.strip())):
    score += 1

print(score)