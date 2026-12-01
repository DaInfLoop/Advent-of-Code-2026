from aoc_utils import get_input
from collections import Counter

data = get_input("d1")
counter = Counter(data.splitlines())
common = counter.most_common()

part1 = 1
for k, _ in common[:3]:
    part1 *= int(k)

print("PART 1 ANSWER:", part1)

part2 = 1
for k, _ in common[-3:]:
    part2 *= int(k)

print("PART 2 ANSWER:", part2)