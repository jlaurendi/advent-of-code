from pathlib import Path


def parse(text):
    return [list(line) for line in text.splitlines()]

def deduce_traces(board):
    pass

def calc_print_time(board):
    base_times = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    total_time = 0
    for i in range(len(board)):
        for j in range(len(board[0])):
            curr_char = board[i][j]
            if curr_char in ['.', '#']:
                continue

            base_time = base_times[curr_char]
            pos_factor = (i + 1 + 1000 * j)
            total_time += base_time * pos_factor

    return total_time

def part_one(text):
    board = parse(text)
    deduce_traces(board)
    print_time = calc_print_time(board)
    return print_time

def part_two(text):
    data = parse(text)
    return "incomplete"

def test_calc_print_time():
    text = (Path(__file__).parent / "input-test.txt").read_text()
    board = parse(text)
    print_time = calc_print_time(board)
    assert print_time == 50104


if __name__ == "__main__":
    test_calc_print_time()

    # text = (Path(__file__).parent / "input.txt").read_text()
    # print(f"Part one: {part_one(text)}")
    # print(f"Part two: {part_two(text)}")
