from pathlib import Path


def parse(text):
    return text.splitlines()


def get_num_squares(data, x, y):
    if data[x][y] != '#':
        return 0

    num_rows = len(data)
    num_cols = len(data[0])

    max_square_delta = min(num_rows - x, num_cols - y)
    num_squares = 0
    for delta in range(1, max_square_delta):
        c1, c2, c3 = data[x][y + delta], data[x + delta][y], data[x + delta][y + delta]
        if c1 == '#' and c2 == '#' and c3 == '#':
            num_squares += 1

    return num_squares

def get_num_squares_incl_rotated(data, x, y):
    if data[x][y] != '#':
        return 0

    num_rows = len(data)
    num_cols = len(data[0])

    num_squares = 0
    # print("x, y: ", x, y)
    for x_delta in range(num_rows - x):
        for y_delta in range(1, num_cols - y):
            # print("x_delta, y_delta: ", x_delta, y_delta)
            if x_delta == 0 and y_delta == 0:
                continue

            # x = 0, y = 4
            # x_delta = 4, y_delta = 2
            corner_offsets = [
                (x + x_delta, y + y_delta),
                (x + x_delta + y_delta, y + y_delta - x_delta),
                (x + y_delta, y - x_delta)
            ]

            all_trees = True
            for (x_off, y_off) in corner_offsets:
                if x_off < 0 or x_off >= num_rows:
                    all_trees = False
                    break

                if y_off < 0 or y_off >= num_cols:
                    all_trees = False
                    break

                if data[x_off][y_off] != '#':
                    all_trees = False
                    break

            if all_trees:
                # print("found! : ", x, y, x_delta, y_delta)
                num_squares += 1

    return num_squares

def test_get_num_squares():
    data = [
        '#..#',
        '.##.',
        '.##.',
        '#..#'
    ]
    num_sq = get_num_squares(data, 0, 0)
    assert num_sq == 2
    print('get_num_squares tests pass')

# test_get_num_squares()

def part_one(text):
    data = parse(text)

    num_rows = len(data)
    if len(data) == 0:
        raise ValueError('grid not valid')
    num_cols = len(data[0])

    num_squares = 0
    for i in range(num_rows):
        for j in range(num_cols):
            num_squares += get_num_squares(data, i, j)

    return num_squares


# .x...
# ...x.
# .x...
# .....
# .....
# go right, down (x, y) then

def part_two(text):
    data = parse(text)

    num_rows = len(data)
    if len(data) == 0:
        raise ValueError('grid not valid')
    num_cols = len(data[0])

    num_squares = 0
    for i in range(num_rows):
        for j in range(num_cols):
            num_squares += get_num_squares_incl_rotated(data, i, j)

    return num_squares

if __name__ == "__main__":
    # text = (Path(__file__).parent / "input-test.txt").read_text()
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
