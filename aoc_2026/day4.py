with open("./day4.txt", "r") as file:
    barcodes = [line.strip() for line in file.readlines()]


def possible(barcode: str, k: int) -> bool:
    cur = 0
    guess = ["?" for _ in range(k)]

    while cur < len(barcode):
        for i in range(k):
            if cur + i >= len(barcode):
                break

            target = barcode[cur + i]
            if target == "?":
                continue
            elif guess[i] == "?":
                guess[i] = target
            elif guess[i] != target:
                return False
        cur += k

    return True


def min_cost(barcode: str) -> int:
    k = 1
    while not possible(barcode, k):
        k += 1
    return k


print(f"part 1: {sum(map(min_cost, barcodes))}")
print(f"part 2: {min_cost(''.join(barcodes))}")
