import re

NUMBER = re.compile(r'[-\d]+')
TARGET_Y = 2000000

def manhattan_distance(p1, p2):
  return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

sensors = []
for line in open(0):
  x1, y1, x2, y2 = map(int, NUMBER.findall(line))
  sensors.append(((x1, y1), (x2, y2)))

possible_positions = set()
for S, B in sensors:
  distance = manhattan_distance(S, B)
  width = distance - abs(S[1] - TARGET_Y)
  if width < 0:
    continue
  possible_positions.update(range(S[0] - width, S[0] + width + 1))

sensor_positions = set(S[0] for (S,_) in sensors if S[1] == TARGET_Y)
beacon_positions = set(B[0] for (_,B) in sensors if B[1] == TARGET_Y)
print(len(possible_positions - sensor_positions - beacon_positions))
