with open("input.txt", "r", encoding="utf-8") as file:
    content = [line.strip() for line in file.readlines()]

from collections import defaultdict, deque

connections = []

def solve_affine_3x3(points):
    (r1, c1, v1), (r2, c2, v2), (r3, c3, v3) = points

    det = r1 * (c2 - c3) + r2 * (c3 - c1) + r3 * (c1 - c2)

    det_a = v1 * (c2 - c3) + v2 * (c3 - c1) + v3 * (c1 - c2)
    det_b = r1 * (v2 - v3) + r2 * (v3 - v1) + r3 * (v1 - v2)
    det_t = (
        r1 * (c2 * v3 - c3 * v2)
        - c1 * (r2 * v3 - r3 * v2)
        + (r2 * c3 - r3 * c2) * v1
    )

    return det_a / det, det_b / det, det_t / det

for line in content:
    prefix, rest = line.split("-", 1)
    for item in rest.split(","):
        connections.append(f"{prefix}-{item.strip()}")

graph = defaultdict(set)
for conn in connections:
    p1, p2 = conn.split("-")
    graph[p1].add(p2)
    graph[p2].add(p1)

# outer_layer = [node for node, neighbours in graph.items() if len(neighbours) < 4]

# visited = set(outer_layer)
# queue = deque(outer_layer)
# last_layer = []

# while queue:
#     last_layer = list(queue)
#     for _ in range(len(queue)):
#         curr = queue.popleft()
#         for neighbour in graph[curr]:
#             if neighbour not in visited:
#                 visited.add(neighbour)
#                 queue.append(neighbour)
# print(last_layer)

anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

graph = defaultdict(set)
for conn in connections:
    u, v = map(int, conn.split("-"))
    graph[u].add(v)
    graph[v].add(u)

corners = [n for n, nbrs in graph.items() if len(nbrs) == 2]
start = corners[0]
nbrs = list(graph[start])

grid_pos = {}
grid_pos[start] = (0,0)
grid_pos[nbrs[0]] = (0,1)

curr, prev = nbrs[0], start
c = 1
while len(graph[curr]) == 3:
    possible_nodes = []

    for n in graph[curr]:
        if n != prev:
            if len(graph[n]) < 4:
                possible_nodes.append(n)
    nxt = possible_nodes[0]
    c += 1
    grid_pos[nxt] = (0, c)
    prev = curr
    curr = nxt

max_c = c
r = 0

while len(grid_pos) < len(graph):
    above_left = None
    for k in grid_pos:
        if grid_pos[k] == (r, 0):
            above_left = k
            break
    possible_nodes = []
    
    for n in graph[above_left]:
        if n not in grid_pos:
            possible_nodes.append(n)
    r += 1
    grid_pos[possible_nodes[0]] = (r, 0)

    for column in range(1, max_c + 1):
        above = None
        left = None
        diagonal = None

        for k in grid_pos:
            if grid_pos[k] == (r-1, column):
                above = k
            
            if grid_pos[k] == (r, column - 1):
                left = k
            
            if grid_pos[k] == (r - 1, column - 1):
                diagonal = k
        
        above_neighbours = graph[above]
        left_neighbours = graph[left]

        shared_nodes = above_neighbours.intersection(left_neighbours)

        if diagonal in shared_nodes:
            shared_nodes.remove(diagonal)
        
        target = list(shared_nodes)[0]

        grid_pos[target] = (r, column)

pts_x = []
pts_y = []

for node_id in anchors:
    x = anchors[node_id][0]
    y = anchors[node_id][1]

    row = grid_pos[node_id][0]
    col = grid_pos[node_id][1]

    pts_x.append((row, col, x))
    pts_y.append((row, col, y))

a, b, tx = solve_affine_3x3(pts_x)
d, e, ty = solve_affine_3x3(pts_y)

real_coords = {}

for node_id in grid_pos:
    row = grid_pos[node_id][0]
    col = grid_pos[node_id][1]

    rx = a * row + b * col + tx
    ry = d * row + e * col + ty

    real_x = round(rx, 2)
    real_y = round(ry, 2)

    real_coords[node_id] = (real_x, real_y)

print(grid_pos, real_coords[2026])