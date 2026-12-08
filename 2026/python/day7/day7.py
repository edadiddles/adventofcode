import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n")


def dfs(instr, instructions):
    p = instructions[instr].split(" ")
    if "at" in p:
        return [int(c) for c in p[1].split(",")]
    elif "between" in p:
        coords1 = dfs(p[1], instructions)
        coords2 = dfs(p[-1], instructions)
        return [
            int(abs(coords1[0]+coords2[0])/2),
            int(abs(coords1[1]+coords2[1])/2)
        ]
    elif "from" in p:
        coords = dfs(p[-1], instructions)
        for idx, offset in enumerate(p[0].split(",")):
            val = int(offset[1:])
            if "+" in offset:
                coords[idx] += val
            elif "-" in offset:
                coords[idx] -= val
            else:
                print("hmmmmm")
        return coords
    else:
        print("how'd I get here?")
    return ()


instructions = {}
for datum in data:
    t = datum.split(" is ")
    instructions[t[0]] = t[1]

pos = dfs("SHOVEL", instructions)

print(pos)
