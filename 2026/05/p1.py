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
    return str(int(string.replace(str(old), str(new))))

def oct_press(string):
    return str(int(oct(int(string))[2:]))

def bksp_press(string):
    if int(string) == 0:
        return "0"
    if len(string) == 1:
        return "0"
    return str(int(string[:-1]))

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

visited = {"0"}
to_explore = {"0"}
p1 = 0
i = 0

while to_explore:
    my_set = set()
    for button in rows:

        for item in to_explore:
            new_item = press_button(item, button)
            if len(new_item) < 5:
                my_set.add(new_item)

    to_explore = my_set - visited
    visited = visited.union(my_set)
    i += 1
    if i == 3:
        p1 = visited

print(sum([int(x) for x in p1]))
print(sum([int(x) for x in visited]))
