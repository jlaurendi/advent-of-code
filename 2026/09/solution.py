from pathlib import Path


def parse(text):
    return [list(line) for line in text.splitlines()]

CONNECTIONS = {
    '|': {'u', 'd'},
    '-': {'l', 'r'},
    'F': {'r', 'd'},
    '7': {'l', 'd'},
    'L': {'u', 'r'},
    'J': {'l', 'u'},
    '#': set()
}

OPPOSITES = {
    'u': 'd',
    'l': 'r',
    'r': 'l',
    'd': 'u'
}

def get_possible(board, cell):
    i, j = cell
    n, m = len(board), len(board[0])

    neighbors = [
        (i-1, j, 'u'),
        (i+1, j, 'd'),
        (i, j-1, 'l'),
        (i, j+1, 'r')
    ]

    possible = set(CONNECTIONS) - {'#'}

    for r, c, d in neighbors:
        if not (0 <= r < n and 0 <= c < m):
            possible = {p for p in possible
                        if d not in CONNECTIONS[p]}
            continue

        neighbor = board[r][c]

        if neighbor == '.':
            continue

        connects = OPPOSITES[d] in CONNECTIONS[neighbor]

        possible = {p for p in possible
                    if (d in CONNECTIONS[p]) == connects}

    return possible

class ContradictionError(Exception):
    pass

def deduce_cell(board, cell, moves=None):
    i, j = cell
    is_test_cell = i == 3 and j == 4

    if board[i][j] != '.':
        return False

    possible = get_possible(board, cell)

    if not possible:
        raise ContradictionError(cell)

    if is_test_cell:
        print(possible)
        print('exit is test cell')

    if len(possible) == 1:
        if moves is not None:
            moves.append((i, j, board[i][j]))

        board[i][j] = possible.pop()
        return True

    return False



def deduce_traces(board, moves=None, unsolved_cells=None):
    updated = True

    while updated:
        updated = False

        if unsolved_cells:
            for cell in unsolved_cells:
                if deduce_cell(board, cell, moves):
                    updated = True
        else:
            for i in range(len(board)):
                for j in range(len(board[0])):
                    if deduce_cell(board, (i, j), moves):
                        updated = True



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

def make_frame(board, cell, moves):
    return {
        'cell': cell,
        'candidates': list(get_possible(board, cell)),
        'checkpoint': len(moves)
    }

def undo(board, moves, checkpoint):
    while len(moves) > checkpoint:
        i, j, prev = moves.pop()
        board[i][j] = prev

def is_viable_circuit(board):
    n, m = len(board), len(board[0])

    directions = {
        'u': (-1, 0),
        'd': (1, 0),
        'l': (0, -1),
        'r': (0, 1)
    }

    total_traces = sum(
        ch != '#'
        for row in board
        for ch in row
    )

    visited = set()

    for i in range(n):
        for j in range(m):
            if board[i][j] in ('.', '#'):
                continue

            if (i, j) in visited:
                continue

            stack = [(i, j)]
            component_size = 0
            is_closed = True

            while stack:
                r, c = stack.pop()

                if (r, c) in visited:
                    continue

                visited.add((r, c))
                component_size += 1

                for d in CONNECTIONS[board[r][c]]:
                    dr, dc = directions[d]
                    nr, nc = r + dr, c + dc

                    if not (0 <= nr < n and 0 <= nc < m):
                        return False

                    neighbor = board[nr][nc]

                    if neighbor == '.':
                        is_closed = False
                        continue

                    if OPPOSITES[d] not in CONNECTIONS[neighbor]:
                        return False

                    if (nr, nc) not in visited:
                        stack.append((nr, nc))

            if is_closed and component_size != total_traces:
                return False

    return total_traces > 0

def is_valid_circuit(board):
    n, m = len(board), len(board[0])

    traces = {
        (i, j)
        for i in range(n)
        for j in range(m)
        if board[i][j] != '#'
    }

    if not traces:
        return False

    directions = {
        'u': (-1, 0),
        'd': (1, 0),
        'l': (0, -1),
        'r': (0, 1)
    }

    visited = set()
    stack = [next(iter(traces))]

    while stack:
        i, j = stack.pop()

        if (i, j) in visited:
            continue

        if board[i][j] == '.':
            return False

        visited.add((i, j))

        for d in CONNECTIONS[board[i][j]]:
            di, dj = directions[d]
            r, c = i + di, j + dj

            if not (0 <= r < n and 0 <= c < m):
                return False

            neighbor = board[r][c]

            if neighbor in ('.', '#'):
                return False

            if OPPOSITES[d] not in CONNECTIONS[neighbor]:
                return False

            if (r, c) not in visited:
                stack.append((r, c))

    return visited == traces

from collections import deque

SHAPES = "|-F7LJ"
ALL = (1 << len(SHAPES)) - 1

BITS = {
    p: 1 << i
    for i, p in enumerate(SHAPES)
}

EDGE = {
    d: sum(BITS[p] for p in SHAPES if d in CONNECTIONS[p])
    for d in OPPOSITES
}

DIRECTIONS = (
    (-1, 0, 'u'),
    (1, 0, 'd'),
    (0, -1, 'l'),
    (0, 1, 'r')
)


def solve_board(board):
    cells = [
        (r, c)
        for r, row in enumerate(board)
        for c, p in enumerate(row)
        if p != '#'
    ]

    n = len(cells)

    if not n:
        return False

    index = {
        cell: i
        for i, cell in enumerate(cells)
    }

    domains = [
        ALL if board[r][c] == '.' else BITS[board[r][c]]
        for r, c in cells
    ]

    # Precompute neighbors and boundary constraints.
    neighbors = [[] for _ in cells]

    for i, (r, c) in enumerate(cells):
        for dr, dc, d in DIRECTIONS:
            mask = EDGE[d]
            j = index.get((r + dr, c + dc), -1)

            if j == -1:
                domains[i] &= ALL ^ mask
            else:
                neighbors[i].append(
                    (j, mask, EDGE[OPPOSITES[d]])
                )

    if not all(domains):
        return False

    trail = []

    def propagate(queue):
        while queue:
            i = queue.popleft()
            current = domains[i]

            for j, edge, reverse in neighbors[i]:
                old = domains[j]

                if not current & edge:
                    # Connection is impossible.
                    new = old & (ALL ^ reverse)

                elif not current & (ALL ^ edge):
                    # Connection is mandatory.
                    new = old & reverse

                else:
                    continue

                if new != old:
                    if not new:
                        return False

                    trail.append((j, old))
                    domains[j] = new
                    queue.append(j)

        return True

    def connected():
        # Check whether all cells can still belong
        # to a single connected circuit.
        seen = bytearray(n)
        seen[0] = 1
        reached = [0]

        for i in reached:
            current = domains[i]

            for j, edge, _ in neighbors[i]:
                if not seen[j] and current & edge:
                    seen[j] = 1
                    reached.append(j)

        return len(reached) == n

    # Initial constraint propagation.
    if not propagate(deque(range(n))) or not connected():
        return False

    trail.clear()

    undecided = [
        i for i, domain in enumerate(domains)
        if domain.bit_count() > 1
    ]

    def choose():
        best = -1
        minimum = 7

        for i in undecided:
            count = domains[i].bit_count()

            if 1 < count < minimum:
                best = i
                minimum = count

                # Two is the smallest possible
                # unresolved candidate count.
                if count == 2:
                    break

        return best

    frames = []

    while True:
        cell = choose()

        if cell == -1:
            break

        frames.append([
            cell,
            domains[cell],
            len(trail)
        ])

        while frames:
            i, options, checkpoint = frames[-1]

            # Undo changes to this checkpoint.
            while len(trail) > checkpoint:
                j, old = trail.pop()
                domains[j] = old

            if not options:
                frames.pop()
                continue

            # Extract the lowest set bit.
            bit = options & -options
            frames[-1][1] ^= bit

            trail.append((i, domains[i]))
            domains[i] = bit

            if propagate(deque([i])) and connected():
                break

        else:
            return False

    # Write the solution back to the board.
    for i, (r, c) in enumerate(cells):
        board[r][c] = SHAPES[domains[i].bit_length() - 1]

    return True

def part_two(text):
    board = parse(text)
    deduce_traces(board)

    solve_board(board)

    print_time = calc_print_time(board)
    return print_time

def test_calc_print_time():
    text = (Path(__file__).parent / "input-test.txt").read_text()
    board = parse(text)
    print_time = calc_print_time(board)
    assert print_time == 50104

def print_board(board):
    for row in board:
        s = ""
        for col in row:
            s += col
        print(s)


def test_deduce_traces():
    text = (Path(__file__).parent / "input-test-traces.txt").read_text()
    board = parse(text)

    deduce_traces(board)

    print_time = calc_print_time(board)
    assert print_time == 1853455
    print("test_deduce_traces passes")


if __name__ == "__main__":
    # test_calc_print_time()
    # test_deduce_traces()
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
