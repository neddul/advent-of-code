with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')[0]
rows = list(rows)

from collections import defaultdict, Counter

waypoint = ['r', 'o', 'y', 'g', 'b', 'v']

def count_steps(start, target):
    cursor = waypoint.index(start) + 1
    counter = 1
    while True:
        if cursor >= len(waypoint):
            cursor = 0
        if waypoint[cursor] == target:
            return counter
        counter +=1
        cursor +=1

def find_distances(start):
    distances = dict()
    for w in waypoint:
        steps = count_steps(start, w)
        distances[steps] = w
    return distances

rows2 = ['r'] + rows
steps1 = 0
for i in range(len(rows2) - 1):
    steps1 += count_steps(rows2[i], rows2[i+1])

print(steps1)

my_counter = Counter(rows)
steps2 = 0
pos = 'r'
while my_counter:
    d = find_distances(pos)
    for k in reversed(sorted(d.keys())):
        if d[k] in my_counter:
            steps2 += k
            my_counter[d[k]] -= 1
            if my_counter[d[k]] == 0:
                my_counter.pop(d[k])
            break
    pos = d[k]

print(steps2)
