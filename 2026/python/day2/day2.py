import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().split()


waypoints = list("roygbv")
for datum in data:
    pos = 0
    dist = 0
    for d in datum:
        next_pos = waypoints.index(d)
        if next_pos <= pos:
            next_pos += len(waypoints)
        dist += (next_pos - pos)
        pos = next_pos % len(waypoints)

    print(f"{datum[0:6]}: {dist}")
