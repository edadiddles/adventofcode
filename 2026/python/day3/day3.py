import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n--\n")


def count_squares_grid_aligned(i, j, data):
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


def count_squares_rotated(i, j, data):
    cnt = 0
    if data[i][j] != '#':
        return cnt

    num_rows = len(rows)
    x = i+1
    while x < num_rows:
        y = 0
        while y < j:
            if data[x][y] == "#":
                (k, t) = (i+j-y, j+x-i)
                (m, n) = (x+j-y, y+x-i)
                if max(k, t, m, n) < num_rows and data[k][t] == "#" and data[m][n] == "#":
                    cnt += 1
            y += 1
        x += 1

    return cnt


for datum in data:
    rows = datum.split("\n")
    cnt = 0
    rot_cnt = 0
    for i in range(len(rows)):
        for j in range(len(rows[i])):
            cnt += count_squares_grid_aligned(i, j, rows)
            rot_cnt += count_squares_rotated(i, j, rows)

    print("num squares:", cnt)
    print("num squares with rotation:", cnt+rot_cnt)
