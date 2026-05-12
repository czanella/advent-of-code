def parse_row(r):
    tokens = r.strip().split(' ')
    return (tokens[0], int(tokens[3]), int(tokens[6]), int(tokens[13]))

def calculate_distance(reindeer, time):
    _, speed, flight_time, rest_time = reindeer
    distance_per_cycle = speed * flight_time
    cycle = flight_time + rest_time
    full_cycles = time // cycle
    result = distance_per_cycle * full_cycles
    remainder_time = time % cycle
    result += min(remainder_time, flight_time) * speed
    return result

print(max(calculate_distance(parse_row(row), 2503) for row in open('./input.txt')))
