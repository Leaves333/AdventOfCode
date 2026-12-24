from numpy import flip


with open("./day8.txt", "r") as file:
    lines = [line.strip() for line in file]
    seed = lines[0].split()[1]
    start = int(lines[1].strip().split()[2])
    length = int(lines[2].strip().split()[2])

PART_TWO_DELTA = 100000000000000

password = seed
n = 1
while len(password) < start + length:
    substr = password[n - 1 : n + n - 1]
    password = password + "".join(reversed(substr))
    n += 1


calculated = False
part_two_n = 0
part_two_prev_len = 0
part_two_cur_len = len(seed)


def iterations_for_part_two() -> tuple[int, int, int]:
    global part_two_n, part_two_prev_len, part_two_cur_len
    if calculated:
        return part_two_n, part_two_prev_len, part_two_cur_len
    while part_two_cur_len <= PART_TWO_DELTA:
        part_two_n += 1
        part_two_prev_len = part_two_cur_len
        part_two_cur_len += part_two_n
    return part_two_n, part_two_prev_len, part_two_cur_len


def char_at_position(x: int) -> str:

    # base case
    if x < len(seed):
        return seed[x]

    # calculate number of iterations needed
    if x >= PART_TWO_DELTA:
        n, prev_len, cur_len = iterations_for_part_two()
    else:
        n, prev_len, cur_len = 0, 0, len(seed)
    while cur_len <= x:
        n += 1
        prev_len = cur_len
        cur_len += n

    # our target position must be contained
    # within the latest iteration we've added
    delta = x - prev_len
    flipped = n - delta - 1
    return char_at_position(n + flipped - 1)


part_2 = ""
for i in range(length):
    part_2 += char_at_position(PART_TWO_DELTA + start + i - 1)

print(f"part 1: {password[start - 1 : start + length - 1]}")
print(f"part 2: {part_2}")
