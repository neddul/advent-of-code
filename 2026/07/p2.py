with open("input.txt",'r') as f:
    data = f.read()
rows = data.split('\n')
# print(rows)

from collections import defaultdict, Counter

my_dict = dict()
to_explore = set()
finished = set()

for x in rows:
    text = x.split()
    if "at" in x:
        coordinates = text[-1].split(',')
        my_dict[text[0]] = (int(coordinates[0]), int(coordinates[-1]))
        finished.add(text[0])
    else:
        my_dict[text[0]] = text[1:]
        to_explore.add(text[0])



while to_explore:
    new_to_explore = set()
    my_length = len(to_explore)
    print(len(to_explore))
    for item in to_explore:
        text = my_dict[item]
        if text[-2] == 'from':
            neighbor = text[-1]
            tuple1 = my_dict.get(neighbor, None)
            # print(item, text, neighbor, tuple1)

            # if neighbor not in my_dict:
            #     x, y = text[1].split(',')
            #     x = '-' + x[1:] if x[0] == '+' else '+' + x[1:]
            #     y = '-' + y[1:] if y[0] == '+' else '+' + y[1:]

            #     reversed_text = [text[0], f"{x},{y}", text[-2], item]
            #     # print("reversed text", neighbor, reversed_text)
            #     my_dict[neighbor] = reversed_text
            #     new_to_explore.add(neighbor)


            
            if tuple1 is None:
                # my_dict[text[-1]] = "????????"
                new_to_explore.add(text[-1])
            if type(tuple1) == tuple:
                item_tuple = text[1]
                x, y = item_tuple.split(',')

                x = int(x[1:]) if x[0] == '+' else int(x)
                y = int(y[1:]) if y[0] == '+' else int(y)
                
                item_tuple = (tuple1[0] + x, tuple1[1] + y)
                my_dict[item] = item_tuple
                finished.add(item)
            else:
                new_to_explore.add(item)

        elif text[-2] == 'and': # Between
            neighbor1 = my_dict.get(text[-3], None)
            neighbor2 = my_dict.get(text[-1], None)


            # if neighbor1 is None:
            #     my_dict[text[-3]] = "????????"
            #     new_to_explore.add(text[-3])

            # if neighbor2 is None:
            #     my_dict[text[-1]] = "????????"
            #     new_to_explore.add(text[-1])


            if type(neighbor1) == tuple and type(neighbor2) == tuple:
                x = (neighbor1[0] + neighbor2[0]) // 2
                y = (neighbor1[1] + neighbor2[1]) // 2
                

                my_dict[item] = (x, y)
            else:
                new_to_explore.add(item)
            
            

    if len(new_to_explore) == my_length:     
        break
    else:
        to_explore = new_to_explore

print(len(new_to_explore))

# for k, v in my_dict.items():
#         print(k,v)


print(my_dict["SHOVEL"])
print(my_dict["X"])
print(my_dict["MWK"])
print(my_dict["FJP"])


