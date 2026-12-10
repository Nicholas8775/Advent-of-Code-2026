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

total_1 = 0
for i in range(1, len(program)):
    dist = waypoint_modular_map[program[i]] - waypoint_modular_map[program[i-1]]
    if dist < 1:
        dist = 6 + dist
    total_1 += dist

print("Part 1:", total_1)


total_2 = 0
current_waypoint_number = 0
optimised_order = ('r', 'v', 'b', 'g', 'y', 'o')
for index, letter in enumerate(optimised_order):
    tally = program.count(letter)-1 - (letter == 'r')
    if tally == -1:
        continue
    else:
        total_2 += (6 - (index - current_waypoint_number)) + 6 * tally
        current_waypoint_number = index

print("Part 2:", total_2) 
