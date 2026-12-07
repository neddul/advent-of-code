with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')
# print(rows)

from collections import defaultdict, Counter

co_ordinate_dict = dict()
to_explore = set()

for x in rows:
    text = x.split()
    if "at" in x:
        coordinates = text[-1].split(',')
        co_ordinate_dict[text[0]] = (int(coordinates[0]), int(coordinates[-1]))
    else:
        to_explore.add(x)

def reverse_from(text):
    split_text = text.split()
    new_key = split_text[-1]
    old_key = split_text[0]

    x, y = split_text[2].split(',')
    x = '-' + x[1:] if x[0] == '+' else '+' + x[1:]
    y = '-' + y[1:] if y[0] == '+' else '+' + y[1:]

    reversed_text = [new_key, split_text[1], f"{x},{y}", split_text[-2], old_key]
    return ' '.join(reversed_text)
    
# print(reverse_from('PPM is -61,+20 from VS'))

def from_func(text):
    split_text = text.split()
    neighbor = split_text[-1]
    new_key = split_text[0]

    neighbor_coordinate = co_ordinate_dict.get(neighbor, None) # Do we have coordinate for that neighbor
    if type(neighbor_coordinate) == tuple:
        coordinate_offset = split_text[2]
        x, y = coordinate_offset.split(',')

        x = int(x[1:]) if x[0] == '+' else int(x)
        y = int(y[1:]) if y[0] == '+' else int(y)
        
        coordinates = (neighbor_coordinate[0] + x, neighbor_coordinate[1] + y)
        co_ordinate_dict[new_key] = coordinates
        return set()
    else:
        return {text}

def between_func(text): # A = (B+C)/2
    split_text = text.split()
    new_key = split_text[0]
    neighbor1_key, neighbor2_key = split_text[-3], split_text[-1]
    neighbor1 = co_ordinate_dict.get(neighbor1_key, None)
    neighbor2 = co_ordinate_dict.get(neighbor2_key, None)

    if type(neighbor1) == tuple and type(neighbor2) == tuple:
        x = (neighbor1[0] + neighbor2[0]) // 2
        y = (neighbor1[1] + neighbor2[1]) // 2
        co_ordinate_dict[new_key] = (x, y)
        return set()
    
    else:
        return {text}


updated_len = len(to_explore)

while to_explore:
    updated_items = set()
    for item in to_explore:
        if "from" in item:
            new_item = from_func(item)
            if new_item:
                new_item = from_func(reverse_from(item))

            updated_items.update(new_item)
        elif "between" in item:
            updated_items.update(between_func(item))

    if len(updated_items) == updated_len:
        break
    else:
        updated_len = len(updated_items)
        to_explore = updated_items




        # print(item)
print(len(to_explore))
print(co_ordinate_dict["SHOVEL"])