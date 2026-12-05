with open("input.txt",'r') as f:
    data = f.read()
ROWS = data.split('\n')
L = len(ROWS)
W = len(ROWS[0])

def valid_square(coords):
    for (x,y) in coords:
        if ROWS[y][x] != '#':
            return False
    return True

def valid_coords(coords):
    for (x, y) in coords:
        if x >= W or y >= L or x < 0 or y < 0:
            return False
    return True

def check_rotations(coords):
    ul, ur, ll, lr = coords[0], coords[1], coords[2], coords[3]
    nul, nur, nll, nlr = ul, ur, ll, lr

    valid_rotations = set()
    while nul != ur:
        nul = (nul[0]+1, nul[1])
        nur = (nur[0], nur[1]+1)
        nll = (nll[0], nll[1]-1)
        nlr = (nlr[0]-1, nlr[1])
        ncoords = [nul, nur, nll, nlr]
        if valid_coords(ncoords):
            if valid_square(ncoords):
                valid_rotations.add(tuple(sorted(ncoords)))

    return valid_rotations

max_sq_size = max(L, W)

p1 = 0
p2 = set()

for size in range(1, max_sq_size):
    for y in range(L - size):
        for x in range(W - size):

            ul = (x, y)
            ur = (x+size, y)
            ll = (x, y+size)
            lr = (x+size, y+size)
            coords = [ul, ur, ll, lr]
            if valid_coords(coords):
                if valid_square(coords):
                    p1 += 1
            p2 = p2.union(check_rotations(coords))

print(p1)
print(len(p2))
