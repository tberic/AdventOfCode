f = open('input.txt', 'r')
lines = f.readlines()

total = 0
for line in lines:
    jolts = list(map(int, list(line.strip())))
    max = 0
    for i in range(len(jolts)):
        for j in range(i+1, len(jolts)):
            if jolts[i] * 10 + jolts[j] > max:
                max = jolts[i] * 10 + jolts[j]

    print(max)
    total += max

print(total)
f.close()