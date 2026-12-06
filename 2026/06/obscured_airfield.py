with open("input.txt",'r') as f:
    data = f.read()
rows = data.split()
# print(rows)

from math import sqrt
from collections import defaultdict, Counter

connetions = defaultdict(set)

for x in rows:
    k, v = x.split('-')
    v = v.split(',')
    # print(k, v)
    for num in v:
        connetions[int(k)].add(int(num))
        connetions[int(num)].add(int(k))

corners = set()
edges = set()

for k, v in connetions.items():
    if len(v) == 2:
        corners.add(k)
    elif len(v) == 3:
        edges.add(k)


grid = []
for _ in range(int(sqrt(len(connetions.keys())))):
    grid.append(["."]*int(sqrt(len(connetions.keys()))))

n = len(grid)
corner = corners.pop()
visited = {corner}

grid[0][0] = corner

# Pick a direction
neighbor = next(iter(connetions[corner]))

# Construct the first row
for x in range(1, n):
    grid[0][x] = neighbor
    visited.add(neighbor)

    candidates = connetions[neighbor] - visited

    if x < n - 1:
        neighbor = (candidates & (edges | corners)).pop()

# Construct the remaining rows
for y in range(1, n):
    for x in range(n):
        above = grid[y - 1][x]

        neighbor = (connetions[above] - visited).pop()

        grid[y][x] = neighbor
        visited.add(neighbor)

for row in grid:
    print(row)

print(grid[n // 2][n // 2])


