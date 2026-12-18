with open("./day3.txt", "r") as file:
    grid = file.readlines()

trees = set()

part_1 = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] != "#":
            continue

        trees.add((i, j))

        max_size = min(len(grid) - i, len(grid[0]) - j)
        for k in range(1, max_size):
            if (
                grid[i + k][j] == "#"
                and grid[i][j + k] == "#"
                and grid[i + k][j + k] == "#"
            ):
                part_1 += 1

part_2 = 0
for start_x, start_y in trees:
    for other_x, other_y in trees:
        if (start_x, start_y) == (other_x, other_y):
            continue

        dx = start_x - other_x
        dy = start_y - other_y

        if (start_x - dy, start_y + dx) not in trees:
            continue
        if (other_x - dy, other_y + dx) not in trees:
            continue

        part_2 += 1

print(f"part 1: {part_1}")
print(f"part 2: {part_2 // 4}")
