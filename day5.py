from collections import deque
import time
start_time = time.perf_counter()

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

instructions = ["oct","1->9","*9","*5","/3","6","bksp","9","0->2"]

obtained_numbers = set()

def helper(instruction, current):
    if instruction.isdigit():
        current = int(str(current) + instruction)
    elif instruction[0] == "*" and instruction[1:].isdigit():
        current *= int(instruction[1:])
    elif instruction[0] == "/" and instruction[1:].isdigit():
        current //= int(instruction[1:])
    elif instruction == "oct":
        current = int(format(current, 'o'))
    elif instruction == "bksp":
        s = str(current)
        current = int(s[:-1]) if len(s) > 1 else 0
    else:
        old_val, new_val = instruction.split("->")
        current = int(str(current).replace(old_val, new_val))
    return current

# for combo in product(instructions, repeat=3):
#     val = 0
#     for instr in combo:
#         val = helper(instr, val)
#     obtained_numbers.add(val)

# print(sum(obtained_numbers))

visited = {0}
queue = deque([0])

while queue:
    curr = queue.popleft()
    for instr in instructions:
        nxt = helper(instr, curr)
        if 0 <= nxt <= 9999 and nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

print(sum(visited))

end_time = time.perf_counter()
elapsed = end_time - start_time

print(f"Elapsed time: {elapsed:.4f} seconds")