import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n")


sum_instructions = 0
for datum in data:
    w = 0
    num_instructions = len(datum)
    while w < len(datum):
        w += 1
        segment_sets = [None]*w
        for idx, val in enumerate(datum):
            k = idx % w
            if segment_sets[k] is None:
                segment_sets[k] = set()
            if val != "?":
                segment_sets[k] |= set(val)

        if max(len(s) for s in segment_sets) <= 1:
            break

    sum_instructions += w

print("total instructions:", sum_instructions)
