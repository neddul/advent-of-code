with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')
L = len(rows)
W = len(rows[0])

def valid_square(coords, coord_map):
    for (x,y) in coords:
        if coord_map[y][x] != '#':
            return False
    return True

def valid_coords(coords):
    for (x, y) in coords:
        if x >= W or y >= L:
            return False
    return True

max_sq_size = max(L, W)

squares = 0

for size in range(1, max_sq_size):
    for y in range(L):
        for x in range(W):

            ul = (x, y)
            ur = (x+size, y)
            ll = (x, y+size)
            lr = (x+size, y+size)
            coords = [ul, ur, ll, lr]
            if valid_coords(coords):
                if valid_square(coords, rows):
                    squares += 1
                    

print(squares)




            

