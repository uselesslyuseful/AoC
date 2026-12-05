import time
start_time = time.perf_counter()
with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
data = content.split("\n")
rows = len(data)
columns = len(data[0])
# num = 0
# for r in range(rows):
#     for c in range(columns):
#         if data[r][c] != "#":
#             continue

#         max_size = min(rows - r, columns - c)
#         for side in range(1, max_size):
#             if data[r][c+side] == "#" and data[r+side][c] == "#" and data[r+side][c+side] == "#":
#                 num += 1
        
# print(num)
trees = []
for r in range(rows):
    for c in range(columns):
        if data[r][c] == "#":
            trees.append((r,c))
tree_set = set(trees)
squares = set()

for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(i+1, len(trees)):
        r2, c2 = trees[j]

        dr = r2 - r1
        dc = c2 - c1
        result_corner_1, result_corner_2 = (r1-dc, c1+dr), (r2-dc, c2+dr)
        if result_corner_1 in tree_set and result_corner_2 in tree_set:
            squares.add(tuple(sorted([(r1,c1),(r2,c2),result_corner_1, result_corner_2])))
        result_corner_3, result_corner_4 = (r1+dc, c1-dr), (r2+dc, c2-dr)
        if result_corner_3 in tree_set and result_corner_4 in tree_set:
            squares.add(tuple(sorted([(r1,c1),(r2,c2),result_corner_3, result_corner_4])))
print(len(squares))

end_time = time.perf_counter()
elapsed = end_time - start_time

print(f"Elapsed time: {elapsed:.4f} seconds")