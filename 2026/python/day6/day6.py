from collections import deque
import sys

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip().split("\n")


V = set()
E = set()
for datum in data:
    alpha = datum.split("-")
    beta = [int(b) for b in alpha[1].split(",")]
    V |= set([int(alpha[0])] + beta)
    for b in beta:
        E |= set([(int(alpha[0]), b)])

adj_row = [0]*max(V)
adj_list = [adj_row.copy() for _ in range(max(V))]
for e in E:
    adj_list[e[0]-1][e[1]-1] = 1
    adj_list[e[1]-1][e[0]-1] = 1


def bfs(start, adj_list):
    visited = [False] * len(adj_list)
    distances = [-1] * len(adj_list)

    queue = deque(start)
    for v in start:
        visited[v] = True
        distances[v] = 0

    while queue:
        vertex = queue.popleft()

        for neighbor, edge in enumerate(adj_list[vertex]):
            if edge == 1 and not visited[neighbor]:
                visited[neighbor] = True
                distances[neighbor] = distances[vertex] + 1
                queue.append(neighbor)

    return distances


boundary_vertices = []
for vertex, edge_list in enumerate(adj_list):
    if sum(edge_list) == 4:
        continue

    boundary_vertices.append(vertex)


distances = bfs(boundary_vertices, adj_list)
print("center vertex:", distances.index(max(distances))+1)

