
start = "roygbv"
opt = "rvbgyo"

with open("test.txt", "r") as file:
    code = file.readline().strip()

track = 0
count = 0
d = {}
new_code = ''

for i in code:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in opt:
    new_code += i*d.get(i, 0)

for s in new_code:
    val = 0

    if start[track] == s:
        if track == 5:
            track = 0
        else:
            track += 1
        val += 1

    while start[track] != s:
        if track == 5:
            track = 0
            val += 1
            continue

        track += 1
        val += 1
    count += val

print(count)
