with open("input.txt",'r') as f:
    data = f.read()
rows = data.split()
print(rows)


from collections import defaultdict, Counter

def normal_press(string, button):
    return str(int(string + str(button)))

def multiplied_press(string, button):
    return str(int(string)*int(button))

def divide_press(string, button):
    return str(int(string) // int(button))

def remap_press(string, old, new):
    return string.replace(str(old), str(new))

def oct_press(string):
    return str(int(oct(int(string))[2:]))

def bksp_press(string):
    if int(string) == 0:
        return "0"
    if len(string) == 1:
        return "0"
    return string[:-1]

def press_button(string, button):
    if "bksp" in button:
        return bksp_press(string)
    if "oct" in button:
        return oct_press(string)
    if "->" in button:
        return remap_press(string, button[1], button[-2])
    if "/" in button:
        return divide_press(string, button[-2])
    if "*" in button:
        return multiplied_press(string, button[-2])
    return normal_press(string, button[-2])

my_dict = defaultdict(list)

from itertools import product


for i in range(4):
    for combo in product(rows, repeat=i):
        string = "0"
        for button in combo:
            
            string = press_button(string, button)
            
        my_dict[int(string)].append(combo)

print(sum(my_dict.keys()))


