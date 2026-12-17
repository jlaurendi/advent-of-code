from pathlib import Path


def parse(text):
    lines = text.splitlines()
    instructions = []
    for line in lines:
        condition = None
        right = line.split(' = ')[1] # discard the beginning acc =
        parts = right.split(' if ')
        if len(parts) > 1:
            condition = parts[1]
            condition_op = parts[1].split('acc ')[1][0]
            condition_val = int(parts[1].split('acc ')[1][2:])
            condition = {
                'op': condition_op,
                'val': condition_val
            }

        op = '+' if '+' in parts[0] else '-'
        if op == '+':
            val = int(parts[0].split(' + ')[1])
        else:
            val = int(parts[0].split(' - ')[0])

        instruction = {
            'condition': condition,
            'inst': parts[0],
            'val': val,
            'op': op
        }
        instructions.append(instruction)
    return instructions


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
