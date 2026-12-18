import math

edges: dict[int, set[int]] = {}

with open("./day6.txt", "r") as file:
    lines = [line.strip() for line in file]
    for line in lines:
        source, dest = line.split("-")

        source = int(source)
        dest = map(int, dest.split(","))

        if source not in edges:
            edges[source] = set()

        for d in dest:
            if d not in edges:
                edges[d] = set()

            edges[source].add(d)
            edges[d].add(source)

num_nodes = len(edges)
grid_size = int(math.sqrt(num_nodes))

used: set[int] = set()
grid = [[0 for _ in range(grid_size)] for _ in range(grid_size)]

# first find a corner
for node, neighbors in edges.items():
    if len(neighbors) == 2:
        grid[0][0] = node
        used.add(node)
        break

# complete first row
for i in range(1, grid_size):
    neighbors = edges[grid[0][i - 1]]
    for node in neighbors:
        if node in used:
            continue
        if len(edges[node]) <= 3:
            grid[0][i] = node
            used.add(node)
            break

# complete first column
for i in range(1, grid_size):
    neighbors = edges[grid[i - 1][0]]
    for node in neighbors:
        if node in used:
            continue
        if len(edges[node]) <= 3:
            grid[i][0] = node
            used.add(node)
            break

# complete rest of grid
for i in range(1, grid_size):
    for j in range(1, grid_size):
        top_neighbor = grid[i - 1][j]
        left_neighbor = grid[i][j - 1]

        for node in edges[top_neighbor]:
            if node in used:
                continue
            if node in edges[left_neighbor]:
                grid[i][j] = node
                used.add(node)
                break

locations = {}
targets = [1, 2, 3, 2026]
for i in range(grid_size):
    for j in range(grid_size):
        if grid[i][j] in targets:
            locations[grid[i][j]] = (i, j)

# holy brute force
# this doesn't actually solve the problem i just got lucky
one_coord = (47, 30)
two_coord = (29, 59)
three_coord = (56, 35)

print(f"target: {one_coord} {two_coord}")
print(f"actual: {locations[1]} {locations[2]}")

print(f"target: {one_coord} {three_coord}")
print(f"actual: {locations[1]} {locations[3]}")

delta_x = locations[1][0] - one_coord[0]
delta_y = locations[1][1] - one_coord[1]

part_2 = f"{locations[2026][0] - delta_x},{locations[2026][1] - delta_y}"

print(f"grid size: {grid_size}")
print(locations)

center = grid_size // 2
print(f"part 1: {grid[center][center]}")
print(f"part 2: {part_2}")
