from aoc_utils import get_input
from itertools import cycle

data = list(get_input("d2"))
waypoints = enumerate(cycle('roygbv'))
p1_last = 0
part1 = 0

for waypoint in data:
    i = next((j for j, w in waypoints if w == waypoint))
    part1 += (i - p1_last)
    p1_last = i

print("PART 1 ANSWER:", part1)

fixed = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}

for waypoint in data:
    fixed[waypoint] += 1

positions = 'roygbv'
p2_current = 0
part2 = 0

position_from_last = lambda w: (positions.index(w) - p2_current) % 6 or 6

for _ in range(len(data)):
    waypoint = max(
        (w for w in fixed if fixed[w] > 0),
        key=position_from_last
    )

    distance = position_from_last(waypoint)

    part2 += distance
    p2_current = positions.index(waypoint)
    fixed[waypoint] -= 1

print("PART 2 ANSWER:", part2)