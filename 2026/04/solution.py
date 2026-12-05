from collections import deque
import itertools
from pathlib import Path



def parse(text):
    return text.splitlines()

def calc_num_unique(s):
    chars = set()
    num_unique = 0
    for char in s:
        if char not in chars and char != '?':
            chars.add(char)
            num_unique += 1
    return num_unique

def check_barcode(full_barcode, short_barcode):
    cnt = 0
    short_n = len(short_barcode)
    long_n = len(full_barcode)
    while cnt < long_n:
        for i in range(short_n):
            curr_idx = i + cnt
            if curr_idx == long_n:
                return True

            curr_char = full_barcode[curr_idx]
            if curr_char != '?' and curr_char != short_barcode[i]:
                return False

        cnt += short_n
        # print(cnt)

    return True

insts = list('roygbv')


def check_partial_barcode(full_barcode, next_char, next_char_index, partial_len):
    n = len(full_barcode)
    curr_idx = next_char_index
    while curr_idx < n:
        if full_barcode[curr_idx] != '?' and full_barcode[curr_idx] != next_char:
            return False
        curr_idx += partial_len

    return True

def cartesian_product(insts, n, barcode):
    q = deque([""])

    while q:
        nxt = q.pop()
        if len(nxt) == n:
            yield nxt
            continue

        for inst in insts:
            if check_partial_barcode(barcode, inst, len(nxt + inst) - 1, n):
                q.append(nxt + inst)

def calc_min_instrs(barcode):
    # start at the num unique chars in the string as a lower bound
    num_unique_chars = calc_num_unique(barcode)
    if num_unique_chars == 0:
        return 1

    for len_attempt in range(num_unique_chars, len(barcode)):
        for short_barcode_attempt in cartesian_product(insts, len_attempt, barcode):
            if check_barcode(barcode, short_barcode_attempt):
                return len_attempt

    return len(barcode)

def part_one(text):
    barcodes = parse(text)
    sum_min_insts = 0
    for barcode in barcodes:
        sum_min_insts += calc_min_instrs(barcode)

    return sum_min_insts


def part_two(text):
    data = parse(text)
    barcode = "".join(data)
    return calc_min_instrs(barcode)


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
    # print(calc_min_instrs("??b?????"))
    # print(calc_min_instrs("??bg?v??"))
