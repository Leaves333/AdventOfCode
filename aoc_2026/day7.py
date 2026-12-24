from enum import Enum
import numpy as np


class LocationType(Enum):
    EXACT = 1
    DELTA = 2
    BETWEEN = 3


class Location:
    def __init__(self, name: str, variant: LocationType):
        self.calculated = False
        self.name = name
        self.variant = variant

        self.x = 0
        self.y = 0

    def set_delta(self, dx: int, dy: int, from_location: str):
        self.from_location = from_location
        self.dx = dx
        self.dy = dy

    def set_between(self, loc_A: str, loc_B: str):
        self.loc_A = loc_A
        self.loc_B = loc_B


def location_from_string(input: str) -> Location:
    tokens = input.split()
    name = tokens[0]
    if tokens[2] == "at":
        loc = Location(name, LocationType.EXACT)
        loc.x, loc.y = map(int, tokens[3].split(","))
        return loc
    elif tokens[2] == "between":
        loc = Location(name, LocationType.BETWEEN)
        loc.set_between(tokens[3], tokens[5])
        return loc
    else:
        loc = Location(name, LocationType.DELTA)
        dx, dy = map(int, tokens[2].split(","))
        loc.set_delta(dx, dy, tokens[4])
        return loc


with open("./day7.txt", "r") as file:
    lines = [line.rstrip() for line in file]

locations = list(map(location_from_string, lines))
location_dict: dict[str, Location] = {}
for loc in locations:
    location_dict[loc.name] = loc


def get_location(name: str) -> tuple[int, int]:
    loc = location_dict[name]
    if loc.calculated:
        return (loc.x, loc.y)

    loc.calculated = True
    match loc.variant:
        case LocationType.EXACT:
            # exact location should already be populated
            pass
        case LocationType.DELTA:
            base_x, base_y = get_location(loc.from_location)
            loc.x, loc.y = base_x + loc.dx, base_y + loc.dy
        case LocationType.BETWEEN:
            ax, ay = get_location(loc.loc_A)
            bx, by = get_location(loc.loc_B)
            loc.x, loc.y = (ax + bx) // 2, (ay + by) // 2
    return (loc.x, loc.y)


ans_x, ans_y = get_location("SHOVEL")
print(f"part 1: {ans_x},{ans_y}")

# create a map from key name to index in matrix
key_set: set[str] = set()
for loc in locations:
    key_set.add(loc.name)
    match loc.variant:
        case LocationType.EXACT:
            pass
        case LocationType.DELTA:
            key_set.add(loc.from_location)
        case LocationType.BETWEEN:
            key_set.add(loc.loc_A)
            key_set.add(loc.loc_B)

keys: list[str] = sorted(key_set)
x_coord: dict[str, int] = {}
y_coord: dict[str, int] = {}

for i in range(len(keys)):
    x_coord[keys[i]] = 2 * i
    y_coord[keys[i]] = 2 * i + 1

# init matrices for numpy linear equation solver
row_size = 2 * len(locations)
col_size = 2 * len(keys)
a = np.zeros((row_size, col_size), dtype=int)
b = np.zeros(row_size)

# fill in matrices based on locations
for i in range(len(locations)):
    loc = locations[i]
    match loc.variant:
        case LocationType.EXACT:
            a[2 * i][x_coord[loc.name]] = 1
            b[2 * i] = loc.x
            a[2 * i + 1][y_coord[loc.name]] = 1
            b[2 * i + 1] = loc.y
        case LocationType.DELTA:
            a[2 * i][x_coord[loc.name]] = 1
            a[2 * i][x_coord[loc.from_location]] = -1
            b[2 * i] = loc.dx

            a[2 * i + 1][y_coord[loc.name]] = 1
            a[2 * i + 1][y_coord[loc.from_location]] = -1
            b[2 * i + 1] = loc.dy
        case LocationType.BETWEEN:
            a[2 * i][x_coord[loc.name]] = 2
            a[2 * i][x_coord[loc.loc_A]] = -1
            a[2 * i][x_coord[loc.loc_B]] = -1

            a[2 * i + 1][y_coord[loc.name]] = 2
            a[2 * i + 1][y_coord[loc.loc_A]] = -1
            a[2 * i + 1][y_coord[loc.loc_B]] = -1

solution = np.linalg.lstsq(a, b)[0]

ans_x = round(solution[x_coord["X"]])
ans_y = round(solution[y_coord["X"]])
print(f"part 2: {ans_x},{ans_y}")
