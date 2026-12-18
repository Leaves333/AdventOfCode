with open("./day2.txt", "r") as file:
    program = file.read().rstrip()

color_to_mod = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

color_freqs = {}

part_1 = 0
for c in program:
    target_mod = color_to_mod[c]

    cur = part_1 % 6
    if target_mod <= cur:
        target_mod += 6
    part_1 += target_mod - cur

    if c not in color_freqs:
        color_freqs[c] = 0
    color_freqs[c] += 1

part_2 = 0
if "r" in color_freqs:
    part_2 += 6 * color_freqs["r"]

ordering = "vbgyo"
travel_penalty = 1
for c in ordering:
    if c in color_freqs:
        part_2 += 6 * color_freqs[c]
        part_2 -= travel_penalty
        travel_penalty = 1
    else:
        travel_penalty += 1

print(f"part 1: {part_1}")
print(f"part 2: {part_2}")
