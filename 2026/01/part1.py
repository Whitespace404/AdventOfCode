with open("input.txt", "r") as f:
    k = [int(i) for i in f.read().split("\n")]

ht = dict()

for i in k:
    if i in ht:
        ht[i] += 1
    else:
        ht[i] = 1

product = 1
for key in ht.keys():
    if (
        ht[key] > 5
    ):  # ugly code in the interst of time - eyeballed what the greatest 3 would be by looking at the ht
        product *= key

print(product)
