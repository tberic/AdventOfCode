f = open('input.txt')
nums = [int(line) for line in f]

freq = {}
for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 0

freq = sorted(freq.items(), key=lambda item : item[1])

sol = freq[-1][0] * freq[-2][0] * freq[-3][0]
print(sol)