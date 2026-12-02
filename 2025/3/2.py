f = open('input.txt', 'r')
lines = f.readlines()

total = 0
for line in lines:
    jolts = list(line.strip())
    max_jolts = []
    for i in range(12, 0, -1):
        use_index = jolts.index(max(jolts[:len(jolts) - i + 1]))
        max_jolts.append(jolts[use_index])        
        jolts = jolts[use_index+1:]
    
    print(max_jolts)
    total += int("".join(max_jolts))

print(total)
f.close()