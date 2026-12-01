with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')

from collections import defaultdict

freq = defaultdict(int)
for row in rows:
    freq[row] += 1

freq_tuple_sorted = sorted([(k, v) for k,v in freq.items()], key=lambda tup: tup[1])
p1, p2 = 1, 1

for (k, v) in freq_tuple_sorted[-3:]:
    p1 *= int(k)

for (k, v) in freq_tuple_sorted[:3]:
    p2 *= int(k)

print(p1, p2)
