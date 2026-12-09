import pprint
input_numbers = open("input.txt", 'r')

tally = {"0": 0}

for number in input_numbers:
    fixed_number = number.strip()
    if fixed_number.strip() in tally:
        tally[fixed_number] += 1
    else:
        tally[fixed_number] = 1

pprint.pprint(tally) 
