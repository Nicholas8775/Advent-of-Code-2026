input_waypoints = open("input.txt", 'r')

waypoint_modular_map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

program = 'r' + input_waypoints.readline()

print(program)