with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')

seed = rows[0].split()[-1]
password_start = int(rows[1].split()[-1]) + 100_000_000_000_000
password_length = int(rows[2].split()[-1])  
print(seed)
print(password_start)
print(password_length)

from collections import defaultdict, Counter

goal = password_start + password_length
password_string = seed
strlen = len(password_string)

i = 0
expander = 1
while strlen < goal:
    # print(password_string)
    expand_string = ""
    
    expand_string += password_string[i:i+expander]
    password_string += ''.join(reversed(expand_string))
    strlen = len(password_string)
    i += 1
    expander += 1

print(password_string[password_start-1:password_start+password_length-1])



