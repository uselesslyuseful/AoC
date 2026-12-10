from itertools import groupby
from collections import deque
import heapq

with open("input.txt", "r", encoding="utf-8") as file:
    content = [line.strip() if line != "\n" else line for line in file.readlines()]

regions = [list(group) for is_delim, group in groupby(content, key=lambda x: x == "\n") if not is_delim]

def min_total_steps(grid):
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = deque()
    robots = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                dist[r][c] = 0
                queue.append((r, c))
            elif grid[r][c] == "@":
                robots.append((r, c))
    directions = [(-1, 0), (1, 0), (0, -1), (0,1)]
    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and dist[nr][nc] == -1):
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    total_steps = 0
    for r, c in robots:
        if dist[r][c] == -1:
            return -1
        total_steps += dist[r][c]
    return total_steps

def min_steps(grid):
    rows, cols = len(grid), len(grid[0])
    dirs = [(-1, 0), (1, 0), (0, -1), (0,1)]
    n = rows * cols

    shelters, robots = [], []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                shelters.append(r * cols + c)
            elif grid[r][c] == "@":
                robots.append(r * cols + c)
    shelter_set = set(shelters)

    next = [[0] * n for _ in dirs]
    for d, (dr, dc) in enumerate(dirs):
        for r in range(rows):
            for c in range(cols):
                i = r * cols + c
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                    next[d][i] = nr * cols + nc
                else:
                    next[d][i] = i
    dist = [-1] * n
    q = deque(shelters)
    for s in shelters:
        dist[s] = 0
    while q:
        i = q.popleft()
        r, c = divmod(i, cols)
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                j = nr * cols + nc
                if dist[j] == -1:
                    dist[j] = dist[i] + 1
                    q.append(j)
    start = frozenset(robots)
    k = len(robots)
    h = lambda s: max(dist[p] for p in s)
    is_goal = lambda s: all(p in shelter_set for p in s)
    best = {start: 0}
    tie = 0
    heap = [(h(start), 0, tie, start)]
    while heap:
        f, g, _, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        if is_goal(state):
            return g
        for d in range(4):
            move = next[d]
            new = frozenset(move[p] for p in state)
            if len(new) < k:
                continue
            ng = g + 1
            if ng < best.get(new, float('inf')):
                best[new] = ng
                tie += 1
                heapq.heappush(heap, (ng + h(new), ng, tie, new))
    return -1

all_steps = 1
for region in regions:
    all_steps *= min_steps(region)
print(all_steps)