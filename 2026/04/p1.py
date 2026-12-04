with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')

def compare(splits):
    for x in range(len(splits[0])):
        my_set = set()
        my_set.add(splits[0][x])

        for y in range(1, len(splits)):
            my_set.add(splits[y][x])
            if len(my_set) > 2 or (len(my_set) == 2 and '?' not in my_set):
                return False
    return True

def find_min_price(barcode):
    for i in range(1, len(barcode) + 1):
        start=0
        splits = []
        for j in range(1, len(barcode)+1):
            split = barcode[start:j*i]
            if len(split) < i:
                split += '?' * (i - len(split))
                splits.append(split)
                break
            start = j*i
            splits.append(split)

        if compare(splits):
            break
    return i

p1 = 0
barcode_long = ""

for barcode in rows:
    barcode_long += barcode
    p1 += find_min_price(barcode)

print(p1)
print(find_min_price(barcode_long))
