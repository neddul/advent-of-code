with open("input_test.txt",'r') as f:
    data = f.read()
rows = data.split('\n')

seed = rows[0].split()[-1]
password_length = int(rows[2].split()[-1])  
password_start = int(rows[1].split()[-1]) #+ 100_000_000_000_000
print(seed)
print(password_start)
print(password_length)

from collections import defaultdict, Counter

goal = (password_start + password_length) 
password_string = seed
strlen = len(password_string)


import math

def steps(s, x):
    if s >= x:
        return 0
    return math.ceil((math.sqrt(1 + 8 * (x - s)) - 1) / 2)


steps_needed = steps(strlen, goal)
print(steps_needed)
steps_needed2 = steps(strlen, steps_needed*2)
print(steps(strlen, steps_needed))
print(steps_needed % password_length)


# i = 0
expander = 1
print(steps_needed)
for i in range(steps_needed2):
    # if i % 100 == 0:
    #     print(i, '/', steps_needed2)
    print(password_string)
    expand_string = ""
    
    expand_string += password_string[i:i+expander]
    # print(expand_string)
    # print(pa)
    password_string += ''.join(reversed(expand_string))
    strlen = len(password_string)
    # i += 1
    expander += 1
print(len(password_string))
print(password_string)
print(password_string[steps_needed-2:steps_needed+password_length])
# print(password_string[-20000:])
# print(password_string[password_start-1:password_start+password_length-1])
