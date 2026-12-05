from pathlib import Path


def parse(text):
    return text.splitlines()


def part_one(text):
    data = parse(text)
    print(data)
    return "incomplete"


def part_two(text):
    data = parse(text)
    return "incomplete"


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
