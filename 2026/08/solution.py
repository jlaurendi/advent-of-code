from pathlib import Path


def parse(text):
    lines = text.splitlines()
    seed = lines[0].split("Seed: ")[1]
    pw_start = int(lines[1].split(" start: ")[1])
    pw_len = int(lines[2].split("length: ")[1])
    return seed, pw_start, pw_len

def calc_password(seed, pw_start, pw_len):
    n = len(seed)
    def get_char(idx):
        while idx >= n:
            i = 0
            start = n

            while idx >= start + i + 1:
                start += i + 1
                i += 1

            offset = idx - start
            idx = 2 * i - offset
        return seed[idx]

    pwd = ''
    for i in range(pw_start - 1, pw_start + pw_len - 1):
        pwd += get_char(i)

    return pwd



def part_one(text):
    seed, pw_start, pw_len = parse(text)
    # print(seed, pw_start, pw_len)
    pwd = calc_password(seed, pw_start, pw_len)
    return pwd


def part_two(text):
    offset = 100000000000000
    seed, pw_start, pw_len = parse(text)
    pwd = calc_password(seed, pw_start + offset, pw_len)
    return pwd


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    # text = (Path(__file__).parent / "input-test.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
