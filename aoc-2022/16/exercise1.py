import re
import heapq

# Classes and definitions
class Valve:
  def __init__(self, key, rate):
    self.key = key
    self.rate = rate
    self.neighbors = set()
    self.distances = {self: 0}

  def compute_distances(self):
    queue = [self]
    while queue:
      current = queue[0]
      queue = queue[1:]
      for neighbor in current.neighbors:
        if neighbor not in self.distances:
          self.distances[neighbor] = self.distances[current] + 1
          queue.append(neighbor)

    self.distances = {
      valve:distance
      for (valve,distance) in self.distances.items()
      if valve.rate > 0 and valve != self
    }

  def __hash__(self):
    return hash(self.key)

  def __eq__(self, other):
    return self.key == other.key


class Drone:
  def __init__(self, valve, remaining_valves, remaining_time, score = 0):
    self.valve = valve
    self.remaining_valves = set(remaining_valves)
    self.remaining_time = remaining_time
    self.score = score

  def deploy(self, score_bound):
    clones = [
      Drone(
        target_valve,
        self.remaining_valves,
        self.remaining_time - self.valve.distances[target_valve],
        self.score,
      )
      for target_valve in self.valve.distances
      if self.valve.distances[target_valve] < (self.remaining_time - 1) and target_valve in self.remaining_valves
    ]
    if self.valve in self.remaining_valves:
      clones.append(
        Drone(
          self.valve,
          self.remaining_valves - {self.valve},
          self.remaining_time - 1,
          self.score + (self.remaining_time - 1) * self.valve.rate,
        )
      )

    return list(filter(lambda c:c.estimate() >= score_bound, clones))

  def estimate(self):
    sorted_valves = sorted(self.remaining_valves, key=lambda v:-v.rate)
    return self.score + sum(
      max((self.remaining_time - (2 * i + 1)), 0) * valve.rate for i, valve in enumerate(sorted_valves)
    )

  def __lt__(self, other):
    return self.score < other.score

  def __le__(self, other):
    return self.score <= other.score

  def __gt__(self, other):
    return self.score > other.score

  def __ge__(self, other):
    return self.score >= other.score

# Parse input
KEY_PARSER = re.compile(r'[A-Z]{2}')
FLOW_RATE = re.compile(r'\d+')

valve_dict = {}
cave = {}

for line in open(0):
  key, *valve_neighbors = KEY_PARSER.findall(line)
  rate = int(FLOW_RATE.findall(line)[0])
  valve_dict[key] = Valve(key, rate)
  cave[key] = valve_neighbors

valves = set(valve_dict.values())

for valve in valves:
  valve.neighbors = set(valve_dict[neighbor] for neighbor in cave[valve.key])

for valve in valves:
  valve.compute_distances()

# Main loop
best_score = 0
drones = [
  (0, Drone(valve_dict['AA'], filter(lambda v:v.rate > 0, valves), 30)),
]
while drones:
  (_, drone) = heapq.heappop(drones)
  next_drones = drone.deploy(best_score)
  if next_drones:
    best_score = max(best_score, *(c.score for c in next_drones))
  for drone in next_drones:
    heapq.heappush(drones, (-drone.score, drone))

print(best_score)
