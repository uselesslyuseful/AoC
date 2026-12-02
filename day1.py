with open("input.txt", "r", encoding="utf-8") as file:
    content = file.readlines()
data = []
for line in content:
    data.append(int(line.strip()))
result = 1
for i in range(3):
    mode = min(set(data), key=data.count)
    data = [x for x in data if x!= mode]
    result *= mode
print(result)