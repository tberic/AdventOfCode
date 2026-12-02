def split_in_n_parts(s, n):
    if len(s) % n != 0:
        return []
    part_length = len(s) // n    
    parts = []
    for i in range(n):
        parts.append(s[i*part_length:(i+1)*part_length])
    return parts

def is_valid(id):
    n = len(id)
    if n == 1:
        return True
    if all(id[i] == id[0] for i in range(1, n)):
        return False
    
    for n_parts in range(2, n//2 + 1):
        parts = split_in_n_parts(id, n_parts)
        if not parts:
            continue
        if all(parts[i] == parts[0] for i in range(1, n_parts)):
            return False
                
    return True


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