f = open("input.txt")
instructions = f.readline()

order = "roygbv"
freq = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

for color in instructions:
        freq[color] += 1

distance = 6 * freq['r'] + 5 + 6 * (freq['v'] - 1) + 5 + 6 * (freq['b'] - 1) + 4 + 6 * (freq['y'] - 1) + 5 + 6 * (freq['o'] - 1)
print(distance)