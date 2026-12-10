input_waypoints = open("input.txt", 'r')

waypoint_modular_map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

program = 'r' + input_waypoints.readline().strip()

total = 0
for i in range(1, len(program)):
    dist = waypoint_modular_map[program[i]] - waypoint_modular_map[program[i-1]]
    if dist < 1:
        dist = 6 + dist
    total += dist

print(total)