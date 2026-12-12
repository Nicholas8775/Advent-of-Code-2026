from pprint import pp
input_file = open("input.txt", 'r')

def get_all_distance_defined_pairs(remaining_trees, starting_tree_x, length_cap):
    lengths = []

    for tree in remaining_trees:
        length = tree[0] - starting_tree_x
        if length <= length_cap:
            lengths.append(length)
    
    return lengths

grid = [list(line.rstrip()) for line in input_file]

tree_sightings = []
for y, line in enumerate(grid):
    tree_sightings.append([(x, y) for x, spot in enumerate(line) if spot == '#'])

pairings = []
for row_of_trees in tree_sightings[:-1]:
    for num, tree in enumerate(row_of_trees[:-1]):
        distances = get_all_distance_defined_pairs(row_of_trees[num+1:], tree[0], len(grid) - tree[1] -1)
        if len(distances) >= 1:
            pairings.append((tree, distances))
    
pp(pairings)
