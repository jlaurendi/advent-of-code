from pathlib import Path


def parse(text):
    return [int(elt) for elt in text.splitlines()]


def part_one(text):
    data = parse(text)
    elt_counts = {}
    for elt in data:
        elt_counts[elt] = elt_counts.get(elt, 0) + 1

    sorted_counts = sorted(elt_counts.items(), key=lambda x: x[1], reverse=True)[:3]
    product = 1
    for elt in sorted_counts:
        product *= elt[0]
    return product


def part_two(text):
    data = parse(text)
    elt_counts = {}
    for elt in data:
        elt_counts[elt] = elt_counts.get(elt, 0) + 1

    sorted_counts = sorted(elt_counts.items(), key=lambda x: x[1], reverse=False)[:3]
    product = 1
    for elt in sorted_counts:
        product *= elt[0]
    return product

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
