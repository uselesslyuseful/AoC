import re
from fractions import Fraction as F
with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

# DOES NOT WORvar2 FOR PT2 AT ALL WTF
# def parse_clue(clue):
#     abs_c, off_c, mid_var3 = [], [], []

#     for label, x, y in re.findall(r'([A-Za-z]+) is at (-?[0-9]+),(-?[0-9]+)', clue):
#         abs_c.append((label, int(x), int(y)))
    
#     for label, dx, dy, ref in re.findall(r'([A-Za-z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Za-z]+)', clue):
#         off_c.append((label, ref, int(dx), int(dy)))

#     for label, p1, p2 in re.findall(r'([A-Za-z]+) is between ([A-Za-z]+) and ([A-Za-z]+)', clue):
#         mid_c.append((label, p1, p2))
#     return abs_c, off_c, mid_c

# def solve_coordinates(abs_c, off_c, mid_c):
#     pos = {}
#     conflicts = []

#     def set_point(name, x, y):
#         if name in pos:
#             if pos[name] != (x, y):
#                 conflicts.append((name, pos[name], (x, y)))
#             return False
#         pos[name] = (x, y)
#         return True
    
#     for label, x, y in abs_c:
#         set_point(label, x, y)
    
#     changed = True
#     while changed:
#         changed = False
#         for label, ref, dx, dy in off_c:
#             if ref in pos:
#                 changed |= set_point(label, pos[ref][0] + dx, pos[ref][1] + dy)
#             if label in pos:
#                 changed |= set_point(ref, pos[label][0] - dx, pos[label][1] - dy)
#         for m, a, b in mid_c:
#             if a in pos and b in pos:
#                 changed |= set_point(m, (pos[a][0] + pos[b][0]) /2, (pos[a][1] + pos[b][1]) /2)
#             if m in pos and b in pos:
#                 changed |= set_point(a, 2*pos[m][0] - pos[b][0], 2*pos[m][1] - pos[b][1])
#             if m in pos and a in pos:
#                 changed |= set_point(b, 2*pos[m][0] - pos[a][0], 2*pos[m][1] - pos[a][1])
#     return pos, conflicts

# pos, conflicts = solve_coordinates(*parse_clue(content))
# print(pos.get("X"))

equations = []
for label, x, y in re.findall(r'([A-Za-z]+) is at (-?[0-9]+),(-?[0-9]+)', content):
    equations.append(({label: 1}, (int(x), int(y))))
for label, dx, dy, r in re.findall(r'([A-Za-z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Za-z]+)', content):
    equations.append(({label: 1, r:-1}, (int(dx), int(dy))))
for m, a, b in re.findall(r'([A-Za-z]+) is between ([A-Za-z]+) and ([A-Za-z]+)', content):
    equations.append(({m:1, a:(-1/2), b:(-1/2)}, (0, 0)))

solved = {}
contradictions = 0

for coeffs, (rx, ry) in equations:
    expression = dict(coeffs)
    cx, cy = 0, 0
    changed = True
    while changed:
        changed = False

        for var in list(expression.keys()):
            if var in solved:
                value = expression[var]
                replacement, (ax, ay) = solved[var]

                cx += value * ax
                cy += value * ay

                for other in replacement:
                    if other in expression:
                        expression[other] += value * replacement[other]
                    else:
                        expression[other] = value * replacement[other]

                del expression[var]

                for other in list(expression.keys()):
                    if expression[other] == 0:
                        del expression[other]

                changed = True
                break

    rx -= cx
    ry -= cy

    if len(expression) == 0:
        if rx != 0 or ry != 0:
            contradictions += 1
    else:
        pivot = list(expression.keys())[0]
        coefficient = expression[pivot]
        del expression[pivot]

        new_expression = {}
        for var in expression:
            new_expression[var] = -expression[var] / coefficient

        new_x = rx / coefficient
        new_y = ry / coefficient

        solved[pivot] = (new_expression, (new_x, new_y))
expression = {"X": 1}
x, y = 0, 0

changed = True
while changed:
    changed = False

    for var in list(expression.keys()):
        if var in solved:
            value = expression[var]
            replacement, (ax, ay) = solved[var]

            x += value * ax
            y += value * ay

            for other in replacement:
                if other in expression:
                    expression[other] += value * replacement[other]
                else:
                    expression[other] = value * replacement[other]

            del expression[var]

            for other in list(expression.keys()):
                if expression[other] == 0:
                    del expression[other]

            changed = True
            break

print("X =", int(x), int(y))