import math

with open("test1.txt", "r") as file:
    x = file.readlines()

val = {}

for i in x:
    c = i.strip()
    if c in val:
        val[c] += 1
    else:
        val[c] = 1

sorted_items_desc = sorted(val.items(), key=lambda val: val[1], reverse=False)
mul = math.prod([int(x[0]) for x in sorted_items_desc[:3]])

print(mul)
