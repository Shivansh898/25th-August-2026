d1 = {"apple": 1, "banana": 2}
d2 = {"banana": 3, "orange": 4}

for key in d2:
    if key in d1:
        d1[key] += d2[key]
    else:
        d1[key] = d2[key]

print(d1)