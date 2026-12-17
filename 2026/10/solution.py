from pathlib import Path


def parse(text):
    lines = text.splitlines()
    grids = []
    grid = []
    for line in lines:
        line = line.strip()
        if line:
            grid.append(list(line))
        else:
            grids.append(grid)
            grid = []

    if grid:
        grids.append(grid)

    return grids


def part_one(text):
    data = parse(text)
    return "incomplete"


def part_two(text):
    data = parse(text)
    return "incomplete"


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
