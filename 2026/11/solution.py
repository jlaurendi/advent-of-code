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

def compute_acc(acc, instructions):
    for instruction in instructions:

        conditional_met = False
        if instruction['condition']:
            cond_op = instruction['condition']['op']
            cond_val = instruction['condition']['val']
            if (cond_op == '>' and acc > cond_val) or (cond_op == '<' and acc < cond_val):
                conditional_met = True
        else:
            conditional_met = True


        if instruction['op'] == '+':
            if conditional_met:
                acc += instruction['val']
        else:
            if conditional_met:
                acc = instruction['val'] - acc

    return acc

def part_one(text):
    instructions = parse(text)
    acc = 2026
    return compute_acc(acc, instructions)

def compute_instruction_rev(curr_val, instruction):
    if instruction['op'] == '+':
        return curr_val - instruction['val']
    else:
        return instruction['val'] - curr_val

def check_conditional(target, instruction):
    if not instruction['condition']:
        return False

    cond_op = instruction['condition']['op']
    cond_val = instruction['condition']['val']
    conditional_met = (cond_op == '>' and target > cond_val) or (cond_op == '<' and target < cond_val)
    return conditional_met

def merge_intervals(intervals):
    merged = []

    for lo, hi in sorted(intervals):
        if lo > hi:
            continue

        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (
                merged[-1][0],
                max(merged[-1][1], hi)
            )
        else:
            merged.append((lo, hi))

    return merged


def part_two(text):
    data = parse(text)
    return "incomplete"


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
