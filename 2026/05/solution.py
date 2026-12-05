import itertools
from pathlib import Path
from collections import deque

def parse(text):
    instructions = text.splitlines()[0].split()
    instructions = [elt.strip('[').strip(']') for elt in instructions]

    buttons = []
    for instruction in instructions:
        parsed_inst = {}
        if instruction == 'bksp':
            parsed_inst['op'] = 'bksp'
        elif instruction == 'oct':
            parsed_inst['op'] = 'oct'
        elif "->" in instruction:
            vals = instruction.split('->')
            parsed_inst['op'] = 'swap'
            parsed_inst['from'] = vals[0]
            parsed_inst['to'] = vals[1]
        elif "/" in instruction:
            parsed_inst['op'] = 'div'
            parsed_inst['val'] = instruction.strip('/')
        elif "*" in instruction:
            parsed_inst['op'] = 'mul'
            parsed_inst['val'] = int(instruction.strip('*'))
        else:
            parsed_inst['op'] = 'append'
            parsed_inst['val'] = instruction

        buttons.append(parsed_inst)

    return buttons

def press_button(btn, curr_val):
    match btn['op']:
        case 'append':
            if curr_val == 0:
                result = int(btn['val'])
            else:
                result = int(str(curr_val) + btn['val'])
        case 'mul':
            result = curr_val * int(btn['val'])
        case 'div':
            result = curr_val // int(btn['val'])
        case 'swap':
            result = int(str(curr_val).replace(btn['from'], btn['to']))
        case 'oct':
            result = int(oct(curr_val)[2:])
        case 'bksp':
            result = int(str(curr_val)[:-1] or '0')
        case _:
            raise ValueError('unknown button press: ' + btn['op'])
    return result if result < 10000 else curr_val

def part_one(text):
    buttons = parse(text)
    # print(buttons)

    NUM_BUTTON_PRESSES = 3
    all_values = set()
    for i in range(NUM_BUTTON_PRESSES + 1):
        for btn_options in itertools.product(buttons, repeat=i):
            val = 0
            # print(i, btn_options)
            for btn in btn_options:
                val = press_button(btn, val)

            # print(val)
            all_values.add(val)


    return sum(list(all_values))


def part_two(text):
    buttons = parse(text)
    all_values = set()
    q = deque([(0, i) for i in range(len(buttons))])

    seen = set()
    while q:
        (curr_val, btn_idx) = q.pop()
        seen.add((curr_val, btn_idx))
        btn = buttons[btn_idx]
        next_val = press_button(btn, curr_val)
        if next_val != curr_val:
            all_values.add(next_val)

            for i in range(len(buttons)):
                next_node = (next_val, i)
                if next_node not in seen:
                    q.append(next_node)

    return sum(list(all_values))


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
