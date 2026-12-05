from operator import ne
from pathlib import Path

from itertools import permutations

waypoints = 'roygbv'
def parse(text):
    return text.splitlines()[0]

def process_step(curr_color, next_color):
    curr_idx, next_idx = waypoints.index(curr_color), waypoints.index(next_color)

    if next_idx > curr_idx:
        return next_idx - curr_idx
    else:
        return next_idx + (len(waypoints) - curr_idx)


def part_one(text):
    data = parse(text)
    dist = 0
    curr_color = 'r'
    for next_color in data:
        diff = process_step(curr_color, next_color)
        dist += diff
        curr_color = next_color
    return dist


def part_two(text):
    waypoints = 'roygbv'

    data = parse(text)
    counts = {}
    for elt in data:
        counts[elt] = counts.get(elt, 0) + 1

    dist = 0
    for count in counts.values():
        dist += len(waypoints) * (count - 1)
    print(dist)

    max_transition_sum = 0
    for combo in permutations(counts.keys(), len(counts.keys())):
        curr_sum = 0
        curr_color = 'r'
        for next_color in combo:
            curr_sum += process_step(curr_color, next_color)
            curr_color = next_color
        max_transition_sum = max(max_transition_sum, curr_sum)

    return dist + max_transition_sum


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    # text = 'roygbv' # 11
    # text = 'vbgyor' # 30
    # text = 'vvvvvv' # 35
    # text = 'roygbvroygbvroygbv' # pt2 - 103
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
