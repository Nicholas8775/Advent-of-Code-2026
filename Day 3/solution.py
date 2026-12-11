from pprint import pp
input_file = open("input.txt", 'r')

grid = [list(line.rstrip()) for line in input_file]

tree_sightings = []
for y, line in enumerate(grid):
    tree_sightings.append([(x, y) for x, spot in enumerate(line) if spot == '#'])

pp(tree_sightings)
