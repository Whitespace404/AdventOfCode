with open("input.txt", "r") as f:
    inp = f.read().rstrip()

k = "roygbv"
d = 0
current_index = 0

for letter in inp:
    if letter == k[current_index]:
        d += 6
        continue

    if letter in k[current_index:]:
        d += k[current_index:].find(letter)
        current_index += k[current_index:].find(letter)
        continue
    else:
        d += (6 - current_index) + k[0:current_index].find(letter)
        current_index = k[0:current_index].find(letter)


print(d)
