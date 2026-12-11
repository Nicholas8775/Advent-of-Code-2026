input_file = open("input.txt", 'r')

grid = [list(line.rstrip()) for line in input_file]

for line in grid:
    for element in line:
        print(element, end="")
    print()