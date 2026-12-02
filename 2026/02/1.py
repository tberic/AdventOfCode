f = open("input.txt")
instructions = f.readline()

order = "roygbv"

distance = 0
pos = 'r'
for color in instructions:    
    step = ( len(order) + order.find(color) - order.find(pos) ) % len(order)
    if step == 0:
        step = len(order)
    distance += step
    pos = color

print(distance)