import re
import heapq
from itertools import permutations
from typing import Dict, List, Set, cast

# Classes and definitions
class Valve:
  def __init__(self, key: str, rate: int):
    self.key = key
    self.rate = rate
    self.neighbors: Set[Valve] = set()
    self.distances: Dict[Valve, int] = {self: 0}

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
      if valve.rate > 0
    }

  def __hash__(self):
    return hash(self.key)

  def __eq__(self, other: object):
    if not isinstance(other, Valve):
      return NotImplemented
    return self.key == other.key


class Agent:
  def __init__(self, valve: Valve, time_to_completion: int = 0):
    self.valve = valve
    self.time_to_completion = time_to_completion

  def clone(self):
    return Agent(self.valve, self.time_to_completion)

class Drone:
  def __init__(
    self,
    agents: List[Agent],
    remaining_valves: List[Valve],
    remaining_time: int,
    score: int = 0,
  ):
    self.agents = list(agents)
    self.remaining_valves = sorted(remaining_valves, key = lambda v: v.key)
    self.remaining_time = remaining_time
    self.score = score

  def clone(self):
    return Drone(
      list(agent.clone() for agent in self.agents),
      self.remaining_valves,
      self.remaining_time,
      self.score,
    )

  def canStep(self):
    return any(
      map(
        lambda x:x.time_to_completion > 0,
        self.agents,
      ),
    )

  def step(self):
    working_agents = list(
      filter(
        lambda a:a.time_to_completion > 0,
        self.agents,
      ),
    )
    if not working_agents:
      return
    step_size = min(agent.time_to_completion for agent in working_agents)
    self.remaining_time -= step_size
    for agent in self.agents:
      agent.time_to_completion -= step_size
      if agent.time_to_completion == 0:
        self.score += agent.valve.rate * self.remaining_time

  def estimate(self):
    all_valves = sorted(
      self.remaining_valves + list(
        agent.valve for agent in self.agents if agent.time_to_completion > 0
      ),
      key=lambda v:v.rate,
      reverse=True
    )
    result = self.score
    for agent_index in range(len(self.agents)):
      for i, valve_index in enumerate(
        range(
          agent_index,
          len(all_valves),
          len(self.agents),
        ),
      ):
        result += all_valves[valve_index].rate * max(0, self.remaining_time - (2 * i + 1))

    return result

  def canBranch(self):
    return len(self.remaining_valves) > 0 and \
      any(
        map(
          lambda x:x.time_to_completion == 0,
          self.agents,
        ),
      )

  def branch(self):
    clones: List[Drone] = []
    next_agents = list(
      filter(
        lambda a: a[1].time_to_completion == 0,
        enumerate(self.agents),
      ),
    )
    valves_list = list(self.remaining_valves)
    if len(valves_list) < len(next_agents):
      valves_list += (len(next_agents) - len(valves_list)) * [None]
    for next_valves in permutations(valves_list, len(next_agents)):
      clone = self.clone()
      for next_agent, next_valve in zip(next_agents, next_valves):
        if next_valve is None:
          continue
        distance = next_agent[1].valve.distances[next_valve]
        clone.agents[next_agent[0]].valve = next_valve
        clone.agents[next_agent[0]].time_to_completion = distance + 1
        clone.remaining_valves.remove(next_valve)
      if clone.canStep():
        clone.step()
      if clone.remaining_time >= 0:
        clones.append(clone)

    return clones

  def __lt__(self, other: "Drone"):
    return self.score < other.score

  def __le__(self, other: "Drone"):
    return self.score <= other.score

  def __gt__(self, other: "Drone"):
    return self.score > other.score

  def __ge__(self, other: "Drone"):
    return self.score >= other.score


# Parse input
KEY_PARSER = re.compile(r'[A-Z]{2}')
FLOW_RATE = re.compile(r'\d+')

valve_dict: Dict[str, Valve] = {}
cave: Dict[str, List[str]] = {}

for line in open(0):
  key, *valve_neighbors = cast(List[str], KEY_PARSER.findall(line))
  rate = int(FLOW_RATE.findall(line)[0])
  valve_dict[key] = Valve(key, rate)
  cave[key] = valve_neighbors

valves = set(valve_dict.values())

for valve in valves:
  valve.neighbors = set(valve_dict[neighbor] for neighbor in cave[valve.key])

for valve in valves:
  valve.compute_distances()

# Main loop
initial_agents = [Agent(valve_dict['AA']), Agent(valve_dict['AA'])]
initial_drone = Drone(
  initial_agents,
  list(filter(lambda v:v.rate > 0, valves)),
  26,
)
drones = [(0, initial_drone)]
best_score = 0
while drones:
  (_, drone) = heapq.heappop(drones)

  if drone.canBranch():
    new_drones = list(
      filter(
        lambda d: d.estimate() > best_score,
        drone.branch(),
      )
    )
    for new_drone in new_drones:
      heapq.heappush(drones, (-new_drone.score, new_drone))
  elif drone.canStep():
    drone.step()
    heapq.heappush(drones, (-drone.score, drone))
  if len(drones) > 0:
    new_best_score = max(best_score, *(d[1].score for d in drones))
    if new_best_score > best_score:
      best_score = new_best_score
      print(new_best_score)

print(best_score)
