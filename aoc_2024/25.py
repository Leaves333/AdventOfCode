locks: list[list[int]] = []
keys: list[list[int]] = []

with open("input.txt", "r") as file:
    lines = file.read().split("\n")

cur_heights = [-1 for _ in range(5)]
for t in range(len(lines)):
    line = lines[t]
    if line == "":
        if lines[t - 1] == ".....":
            locks.append(cur_heights.copy())
        else:
            keys.append(cur_heights.copy())
        cur_heights = [-1 for _ in range(5)]
        continue
    for i in range(5):
        if line[i] == "#":
            cur_heights[i] += 1

part_1 = 0
for lock in locks:
    for key in keys:
        good_combo = True
        for i in range(5):
            if lock[i] + key[i] > 5:
                good_combo = False
                break

        if good_combo:
            part_1 += 1

print(f"part 1: {part_1}")
