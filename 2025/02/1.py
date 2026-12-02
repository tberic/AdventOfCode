def is_valid(id):
    n = len(id)
    if n % 2 == 1:
        return True
    return id[:n//2] != id[n//2:]


f = open('input.txt', 'r')
lines = f.readlines()
line = lines[0].strip()

ranges = line.split(',')
password = 0
for id_range in ranges:
    a, b = map(int, id_range.split('-'))
    for i in range(a, b+1):
        if not is_valid(str(i)):
            password += i

print(password)
f.close()