# with open("input.txt", "r", encoding="utf-8") as file:
#     content = [line.strip() for line in file if line.strip()]
# colors = ["r", "g", "b", "v", "o", "y"]
# required_instructions = 0
# instruction = ""

# def return_instructions(product):
#     n = len(product)
#     for length in range(1, n+1):
#         instruction = ["?"] * length
#         valid = True
#         for i, color in enumerate(product):
#             if color == "?":
#                 continue
#             current_position = i % length
#             if instruction[current_position] == "?":
#                 instruction[current_position] = color
#             elif instruction[current_position] != color:
#                 valid = False
#                 break
#         if valid:
#             return "".join("r" if c == "?" else c for c in instruction)
#     return product

# for line in content:
#     required_instructions += len(return_instructions(line))

# print(required_instructions)

with open("input.txt", "r", encoding="utf-8") as file:
    content = "".join(line.strip() for line in file.readlines())
print(content)
colors = ["r", "g", "b", "v", "o", "y"]
required_instructions = 0
instruction = ""

def return_instructions(product):
    n = len(product)
    for length in range(1, n+1):
        instruction = ["?"] * length
        valid = True
        for i, color in enumerate(product):
            if color == "?":
                continue
            current_position = i % length
            if instruction[current_position] == "?":
                instruction[current_position] = color
            elif instruction[current_position] != color:
                valid = False
                break
        if valid:
            return "".join("r" if c == "?" else c for c in instruction)
    return product

required_instructions += len(return_instructions(content))

print(required_instructions)