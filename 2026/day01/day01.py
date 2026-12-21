file = open("input.txt")

lines = file.readlines()

count = {}

for line in lines:
    val = int(line.strip())

    if count.get(val) is None:
        count[val] = 1
    else:
        count[val] += 1

count = sorted(count.keys(), key=lambda x: count[x], reverse=True)

print("Part 1: ", count[0] * count[1] * count[2])
print("Part 2: ", count[-1] * count[-2] * count[-3])