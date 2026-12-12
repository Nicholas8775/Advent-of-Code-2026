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

# first phase - all possible top left and top right corner combinations defined by top left tree and possible distances to top right corner
pairings = []
for row_of_trees in tree_sightings[:-1]:
    for num, tree in enumerate(row_of_trees[:-1]):
        distances = get_all_distance_defined_pairs(row_of_trees[num+1:], tree[0], len(grid) - tree[1] -1)
        if len(distances) >= 1:
            pairings.append((tree, distances))
    
tally = 0
for candidates in pairings:
    top_left_corner = candidates[0]
    for distance_candidate in candidates[1]:
        if grid[top_left_corner[1] + distance_candidate][top_left_corner[0]] == '#' and \
           grid[top_left_corner[1] + distance_candidate][top_left_corner[0] + distance_candidate] == '#':
            tally += 1

print(tally)
