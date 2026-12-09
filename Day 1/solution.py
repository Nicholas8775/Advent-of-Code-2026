from math import prod
input_numbers = open("input.txt", 'r')

tally = {0: 0}

for number in input_numbers:
    fixed_number = int(number.strip())
    if fixed_number in tally:
        tally[fixed_number] += 1
    else:
        tally[fixed_number] = 1

sorted_tally = sorted(tally.items(), key=lambda item: item[1], reverse=True)[:3]
print(prod([x[0] for x in sorted_tally]))
