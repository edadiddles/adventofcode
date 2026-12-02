import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().split()


def mysort(l, priority_list):
    m = {}
    for i in l:
        if i not in m:
            m[i] = 0

        m[i] += 1

    mysortedlist = []
    c_priority_list = priority_list[0:1]+priority_list[1:][::-1]
    for item in c_priority_list:
        if item not in m:
            continue
        mysortedlist += [item]*m[item]

    return mysortedlist

def calc_dist(datum_list, waypoints):
    pos = 0
    dist = 0
    for d in datum_list:
        next_pos = waypoints.index(d)
        if next_pos <= pos:
            next_pos += len(waypoints)
        dist += (next_pos - pos)
        pos = next_pos % len(waypoints)
    return dist


waypoints = list("roygbv")
for datum in data:
    datum_list = list(datum)
    dist = calc_dist(datum_list, waypoints)
    sorted_datum_list = mysort(datum_list, waypoints)
    opt_dist = calc_dist(sorted_datum_list, waypoints)

    print(f"{datum[0:6]}: {dist}")
    print(f"optimized {datum[0:6]}: {opt_dist}")
