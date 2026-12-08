from math import isqrt
with open("input.txt", "r", encoding="utf-8") as file:
    content = file.readlines()

seed = content[0].strip().replace("Seed: ", "")
start_n = int(content[1].strip().replace("Password start: ", "")) + 100000000000000
length = int(content[2].strip().replace("Password length: ", ""))
counter = 0

# current_password = seed[:]
# while len(current_password) <= length + start_n:
#     new_add = list(current_password[counter:counter+counter+1])
#     new_add.reverse()
#     current_password += "".join(new_add)
#     counter += 1
# password = current_password[start_n-1:start_n-1+length]
# print(password)

s = seed
counter = 0

while len(s) < 2*counter + 1:
    s += s[counter:2*counter+1][::-1]
    counter += 1

base_seed_len = len(s)
base_counter = counter

def get_char(x):
    while x >= base_seed_len:
        n = 2*(x - base_seed_len) + base_counter * (base_counter +1)
        counter = (isqrt(1 + 4*n) -1) //2
        x = 2 *counter + base_seed_len + (counter * (counter+1) - base_counter * (base_counter + 1))//2 - x
    return s[x]

password = "".join(get_char(i) for i in range(start_n - 1, start_n -1 + length))
print(password)