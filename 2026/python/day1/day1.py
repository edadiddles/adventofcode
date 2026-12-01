import sys
import math

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().split("\n")

ids = {}
for datum in data:
    try:
        d = int(datum)
        if d not in ids:
            ids[d] = 0
        ids[d] += 1
    except Exception:
        pass

sort_dict = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))
vals = [item[0] for item in sort_dict.items()]
p = math.prod(vals[0:3])
m = math.prod(vals[-3:])
print(m)
print("most frequent product:", p)
print("least frequent product:", m)
