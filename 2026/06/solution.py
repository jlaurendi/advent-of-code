from collections import defaultdict, deque
from pathlib import Path


def parse(text):
    cxns = text.splitlines()
    adj_list = defaultdict(list)
    for cxn in cxns:
        part = cxn.split('-')
        from_node = part[0]
        to_nodes = part[1].split(',')
        for to_node in to_nodes:
            adj_list[from_node].append(to_node)
            adj_list[to_node].append(from_node)

    return adj_list

def get_working_grid(adj_list):
    n = int(len(adj_list)**0.5)
    grid = [[0] * n for _ in range(n)]

    for node in adj_list:
        if (len(adj_list[node])) == 2:
            grid[0][0] = node
            break

    visited = set()
    visited.add(grid[0][0])

    for i in range(n):
        for j in range(n):
            if i == 0 and j == 0:
                continue
            elif i == 0:
              for adj in adj_list[grid[i][j-1]]:
                # print(adj)
                # print(adj_list[adj])
                num_neighbors = len(adj_list[adj])
                if num_neighbors in [2, 3] and adj not in visited:
                    grid[i][j] = adj
                    visited.add(adj)
                    break
            elif j == 0:
                for adj in adj_list[grid[i-1][j]]:
                    num_neighbors = len(adj_list[adj])
                    if num_neighbors in [2, 3] and adj not in visited:
                        grid[i][j] = adj
                        visited.add(adj)
                        break
            else:
                up = grid[i-1][j]
                left = grid[i][j-1]
                inter = set(adj_list[up]).intersection(set(adj_list[left]))
                for node in inter:
                    if node not in visited:
                        grid[i][j] = node
                        visited.add(node)
    return grid

def part_one(text):
    adj_list = parse(text)

    n = int(len(adj_list)**0.5)
    grid = get_working_grid(adj_list)

    return grid[n//2][n//2]

def get_id_to_coords(grid):
    dict = {}
    n = len(grid)
    for i in range(n):
        for j in range(n):
            dict[grid[i][j]] = (i, j)
    return dict

def flip_pos_in_grid(orig_pos, grid_n):
    return (grid_n - orig_pos[0] - 1, orig_pos[1])

def rot_pos_in_grid(pos, grid_n):
    return (grid_n - 1 - pos[1], pos[0])

def compute_correct_orientation(grid, pins):
    n = len(grid)
    id_to_coords = get_id_to_coords(grid)
    for is_flip in [False, True]:
        for num_rot in [0, 1, 2, 3]:
            offset = None
            offset_match = True
            for pin, final_pos in pins.items():

                print("is_flip = " + str(is_flip) + " num_rot: " + str(num_rot))
                # try all flips and rotations?
                pos = id_to_coords[pin]
                if is_flip:
                    pos = flip_pos_in_grid(pos, n)

                for i in range(num_rot):
                    pos = rot_pos_in_grid(pos, n)

                curr_offset = (final_pos[0] - pos[0], final_pos[1] - pos[1])
                if not offset:
                    offset = curr_offset
                elif offset != curr_offset:
                    offset_match = False
                    break

            if offset_match:
                return offset, is_flip, num_rot

    raise ValueError("no correct offset found")

def compute_final_position(pos, n, is_flip, num_rot, offset):
    if is_flip:
        pos = flip_pos_in_grid(pos, n)

    for i in range(num_rot):
        pos = rot_pos_in_grid(pos, n)

    pos = (pos[0] + offset[0], pos[1] + offset[1])

    return pos

def part_two(text):
    adj_list = parse(text)

    pins = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35)
    }
    TARGET_ID = '2026'


    # pins = {
    #     '1': (11, 20),
    #     '2': (10, 22),
    #     '3': (12, 20)
    # }
    # TARGET_ID = '7'

    n = int(len(adj_list)**0.5)
    grid = get_working_grid(adj_list)
    id_to_coords = get_id_to_coords(grid)

    offset, is_flip, num_rot = compute_correct_orientation(grid, pins)

    pos_2026_orig = id_to_coords[TARGET_ID]
    pos_2026_final = compute_final_position(pos_2026_orig, n, is_flip, num_rot, offset)

    # print("2026: " + id_to_coords[2026])
    return pos_2026_final


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    # text = (Path(__file__).parent / "input-test.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
