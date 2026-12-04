with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')


from collections import defaultdict, Counter

colours = "roygbv"

def combination(n):
    result = ['']

    for i in range(n):
        temp = []

        for combo in result:
            for c in colours:
                temp.append(combo + c)

        result = temp

    return result

def compare(s1, s2):
    for p, b in zip(s1, s2):
        if b != '?' and p != b:
            return False
    return True

def for_possible(possible_printers, barcode):
    barcode_len = len(barcode)
    for possible in possible_printers:
        if compare(possible*barcode_len, barcode):
            return True
    return False


p1 = 0

for barcode in rows:
    barcode_len = len(barcode)
    for i in range(1, barcode_len+1):
        possible_printers = combination(i)
        if for_possible(possible_printers, barcode):
            p1+=i
            break
    
print(p1)
        