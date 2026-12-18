with open("./day1.txt", "r") as file:
    nums = list(map(int, file.readlines()))

freq = {}
for x in nums:
    if x not in freq:
        freq[x] = 0
    freq[x] += 1

freq_tuples = list(reversed(sorted((freq[x], x) for x in freq)))

part_1 = freq_tuples[0][1] * freq_tuples[1][1] * freq_tuples[2][1]
print(f"part 1: {part_1}")

part_2 = freq_tuples[-1][1] * freq_tuples[-2][1] * freq_tuples[-3][1]
print(f"part 2: {part_2}")
