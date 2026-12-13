from multiprocessing import Value
from pathlib import Path


def parse(text):
    lines = text.splitlines()
    grids = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if "Room " in line:
            room = line.split("Room ")[1].strip().strip(":").strip("\"")
            i += 1
            line = lines[i]
            while not line.strip():
                i += 1
                line = lines[i]

            rec_mode = []
            while line.strip():
                rec_mode.append(line)
                i += 1
                line = lines[i]

            i += 1
            line = lines[i]

            while not line.strip():
                i += 1
                line = lines[i]

            mundane_mode = []
            while line.strip():
                mundane_mode.append(line)
                i += 1
                if i == len(lines):
                    break
                line = lines[i]

            while not line.strip() and i < len(lines):
                i += 1
                if i == len(lines):
                    break

                line = lines[i]

            grids[room] = {'mundane_mode': mundane_mode, 'rec_mode': rec_mode}

        else:
            raise ValueError

    return grids

def print_grid(grid):
    for i in range(len(grid)):
        row = ''
        # print(grid[0])
        for j in range(len(grid[0])):
            row += grid[i][j]
        print(row)


def part_one(text):
    grids = parse(text)
    print_grid(grids["D"]["mundane_mode"])
    print_grid(grids["D"]["rec_mode"])
    return "incomplete"


def part_two(text):
    data = parse(text)
    return "incomplete"


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
