import math


def find_k(n):
    k = int(math.sqrt(2*n))
    while k*(k+1) < 2*n:
        k += 1
    return k


def char_at(pos, seed):
    n = len(seed)
    if 0 < pos <= n:
        return seed[pos - 1]
    k = find_k(pos - n)
    return char_at(k + k*(k+1)//2 - pos + n, seed)


f = open('input.txt')
lines = [line.strip() for line in f]

_, seed = lines[0].split(': ')
_, start = lines[1].split(': ')
_, length = lines[2].split(': ')
seed = seed.strip()
start = int(start) + 100_000_000_000_000
length = int(length)

for i in range(length):
    print(char_at(start + i, seed), end='')
