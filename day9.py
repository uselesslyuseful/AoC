with open("input.txt", "r", encoding="utf-8") as file:
    grid = [list(line.strip()) for line in file.readlines()]
from collections import deque
# dl, dlr, du, dd
types = {"|": (0, 0, 1, 1), "-": (1, 1, 0, 0), "F": (0, 1, 0, 1), "7": (1, 0, 0, 1), "L": (0, 1, 1, 0), "J": (1, 0, 1, 0)}
directions = [(0, -1, 0, 1), (0, 1, 1, 0), (-1, 0, 2, 3), (1, 0, 3, 2)]
values = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

rows, cols = len(grid), len(grid[0])
total_tiles = sum(ch != "#" for row in grid for ch in row)

def candidates(g, r, c):
    result = []
    for symbol, connection in types.items():
        ok = True
        for dr, dc, d, opp in directions:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0<= nc < cols) or g[nr][nc] == "#":
                ok = not connection[d]
            elif g[nr][nc] in types:
                ok = connection[d] == types[g[nr][nc]][opp]
            if not ok:
                break
        if ok:
            result.append(symbol)
    return result

def propagate(g):
    queue = deque((r, c) for r in range(rows) for c in range(cols) if g[r][c] == ".")
    while queue:
        r, c = queue.popleft()
        if g[r][c] != ".":
            continue
        cand = candidates(g, r, c)
        if not cand:
            return False
        if len(cand) == 1:
            g[r][c] = cand[0]
            for dr, dc, _, _ in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] == ".":
                    queue.append((nr, nc))
    return True

def loop_check(g):
    seen = set()
    for r in range(rows):
        for c in range(cols):
            if g[r][c] not in types or (r, c) in seen:
                continue
            comp, stack, closed = [], [(r, c)], True
            seen.add((r, c))
            while stack:
                cr, cc = stack.pop()
                comp.append((cr, cc))
                links = 0
                for dr, dc, d, opp in directions:
                    nr, nc = cr + dr, cc + dc
                    if (types[g[cr][cc]][d] and 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] in types and types[g[nr][nc]][opp]):
                        links += 1
                        if (nr, nc) not in seen:
                            seen.add((nr, nc))
                            stack.append((nr, nc))
                if links < 2:
                    closed = False
            if closed and len(comp) != total_tiles:
                return False
    return True
                


# def solve():
#     queue = deque((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == ".")
#     while queue:
#         r, c = queue.popleft()
#         if grid[r][c] != ".":
#             continue
#         cand = candidates(r, c)
#         if len(cand) == 1:
#             grid[r][c] = cand[0]
#             for dr, dc, _, _ in directions:
#                 nr, nc = r + dr, c + dc
#                 if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == ".":
#                     queue.append((nr, nc))
def solve(g):
    if not propagate(g) or not loop_check(g):
        return None
    dots = [(r, c) for r in range(rows) for c in range(cols) if g[r][c] == "."]
    if not dots:
        return g
    r, c = min(dots, key=lambda p: len(candidates(g, *p)))
    for symbol in candidates(g, r, c):
        g2 = [row[:] for row in g]
        g2[r][c] = symbol
        result = solve(g2)
        if result:
            return result
    return None
def total(g):
    return sum(values[g[r][c]] * (1 + r + 1000*c) for r in range(rows) for c in range(cols) if g[r][c] in types)

sol = solve(grid)
print(total(sol))

