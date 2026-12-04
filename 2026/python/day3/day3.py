import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n--\n")


def count_squares(i, j, data):
    cnt = 0
    if data[i][j] != '#':
        return cnt

    num_rows = len(rows)
    y = j+1
    while y < num_rows:
        if data[i][y] == "#":
            x = i + (y - j)
            if x < num_rows and data[x][j] == "#" and data[x][y] == "#":
                cnt += 1
        y += 1

    return cnt


for datum in data:
    rows = datum.split("\n")
    cnt = 0
    for i in range(len(rows)):
        for j in range(len(rows[i])):
            cnt += count_squares(i, j, rows)

    print("num squares:", cnt)
