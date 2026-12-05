import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n")


def get_num_instructions(barcode):
    w = 0
    while w < len(barcode):
        w += 1
        segment_sets = [None]*w
        for idx, val in enumerate(barcode):
            k = idx % w
            if segment_sets[k] is None:
                segment_sets[k] = set()
            if val != "?":
                segment_sets[k] |= set(val)

        if max(len(s) for s in segment_sets) <= 1:
            break

    return w


sum_instructions = 0
for datum in data:
    sum_instructions += get_num_instructions(datum)

print("total instructions:", sum_instructions)

giant_barcode = "".join(data)
print("instructions giant barcode", get_num_instructions(giant_barcode))
