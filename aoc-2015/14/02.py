class Reindeer:
    def __init__(self, speed, flight_time, rest_time):
        self.speed = speed
        self.flight_time = flight_time
        self.rest_time = rest_time
        self.position = 0
        self.seconds_to_fly = flight_time
        self.seconds_to_rest = 0
        self.points = 0

    def step(self):
        if self.seconds_to_fly > 0:
            self.position += self.speed
            self.seconds_to_fly -= 1
            if self.seconds_to_fly == 0:
                self.seconds_to_rest = self.rest_time
        else:
            self.seconds_to_rest -= 1
            if self.seconds_to_rest == 0:
                self.seconds_to_fly = self.flight_time


def parse_reindeer(r):
    tokens = r.strip().split(' ')
    return Reindeer(int(tokens[3]), int(tokens[6]), int(tokens[13]))

reindeers = [parse_reindeer(row) for row in open('./input.txt')]

for _ in range(2503):
    for reindeer in reindeers:
        reindeer.step()
    max_distance = max(reindeer.position for reindeer in reindeers)
    for reindeer in filter(lambda r:r.position == max_distance, reindeers):
        reindeer.points += 1

print(max(reindeer.points for reindeer in reindeers))