def lowest_period(s):
    for p in range(1, len(s)):
        a = list(s[:p])
        for i in range(1, len(s) // p + 1):
            if (i+1)*p >= len(s):
                end = len(s)
            else:
                end = (i+1)*p
            b = s[i*p : end]
            match = True
            for j, char in enumerate(b):
                if a[j] == '?':
                    a[j] = char
                else:
                    if a[j] != char and char != '?':
                        match = False
                        break
            if not match:
                break
        if match:
            return p

    return len(s)
        

f = open('input.txt')
lines = [line.strip() for line in f]

sol = 0
for line in lines:
    p = lowest_period(line)
    print(line, p)
    sol += p
print(sol)