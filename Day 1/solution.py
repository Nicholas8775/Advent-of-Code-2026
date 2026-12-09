input_numbers = open("input.txt", 'r')

for index, line in enumerate(input_numbers):
    print(str(index+1) + ":", line.strip())

input_numbers.close()