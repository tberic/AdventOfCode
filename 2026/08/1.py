f = open('input.txt')
lines = [line.strip() for line in f]

_, seed = lines[0].split(': ')
_, start = lines[1].split(': ')
_, length = lines[2].split(': ')
start = int(start)
length = int(length)

i = 1
while len(seed) < start + length:
    seed += seed[i-1:2*i-1][::-1]
    i += 1

print(seed[start-1:start+length-1])