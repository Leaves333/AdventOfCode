import itertools
import sys

sys.setrecursionlimit(10000)

with open("./day5.txt", "r") as file:
    buttons = [s.lstrip("[").rstrip("]") for s in file.read().strip().split()]


def apply_button(button: str, x: int) -> int:
    if button == "oct":
        return int(oct(x)[2:])
    if button == "bksp":
        return x // 10
    if button[0] == "*":
        return x * int(button[1])
    if button[0] == "/":
        return x // int(button[1])
    if len(button) > 1 and button[1] == "-":
        from_char = button[0]
        to_char = button[3]
        return int(str(x).replace(from_char, to_char))

    # append
    return x * 10 + int(button)


part_1: set[int] = set()

for k in range(1, 4):
    for ordering in itertools.product(buttons, repeat=k):
        cur = 0
        for b in ordering:
            cur = apply_button(b, cur)
        part_1.add(cur)

part_2: set[int] = set()


def helper(cur: int):
    if cur in part_2:
        return
    part_2.add(cur)
    for b in buttons:
        next = apply_button(b, cur)
        if next <= 9999:
            helper(next)


print(f"part 1: {sum(part_1)}")

helper(0)
print(f"part 1: {sum(part_2)}")
