from collections import deque
from heapq import heappop, heappush
import math
from pathlib import Path


def parse(text):
    lines = text.splitlines()
    grids = []
    grid = []
    for line in lines:
        line = line.strip()
        if line:
            grid.append(list(line))
        else:
            grids.append(grid)
            grid = []

    if grid:
        grids.append(grid)

    return grids

def get_positions(grid):
    robot_positions, shelter_positions = [], []

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '@':
                robot_positions.append((i,j))
            elif grid[i][j] == 'S':
                shelter_positions.append((i,j))

    return robot_positions, shelter_positions

def find_min_moves_sync(grid, robot_positions, shelter_positions):
    n, m = len(grid), len(grid[0])
    neighbors = [(-1,0), (1,0), (0,1), (0,-1)]
    total_path_len = 0
    for robot in robot_positions:
        q = deque([(robot, 0)])
        visited = set()
        found = False
        while q:
            ((r, c), path_len) = q.popleft()

            for dr, dc in neighbors:
                new_r, new_c = r+dr, c+dc
                if 0 <= new_r < n and 0 <= new_c < m:
                    if grid[new_r][new_c] == '.' and (new_r, new_c) not in visited:
                        q.append(((new_r, new_c), path_len+1))
                        visited.add((new_r, new_c))
                    elif grid[new_r][new_c] == 'S':
                        grid[new_r][new_c] = '#'
                        found = True
                        path_len += 1
                        break
            if found:
                total_path_len += path_len
                break

    return total_path_len

def find_next_moves(grid, state):
    n, m = len(grid), len(grid[0])
    neighbors = [(-1,0), (1,0), (0,1), (0,-1)]

    next_moves = []

    for dr, dc in neighbors:
        next_state = []

        for r, c in state:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#':
                next_state.append((nr, nc))
            else:
                next_state.append((r, c))

        yield tuple(sorted(next_state))

    return next_moves

def get_shelter_distances(grid, shelter_positions):
    n, m = len(grid), len(grid[0])
    neighbors = [(-1,0), (1,0), (0,1), (0,-1)]

    q = deque(shelter_positions)
    distances = {pos: 0 for pos in shelter_positions}

    while q:
        r, c = q.popleft()

        for dr, dc in neighbors:
            nr, nc = r+dr, c+dc

            if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#' and (nr, nc) not in distances:
                distances[(nr,nc)] = distances[(r,c)] + 1
                q.append((nr, nc))

    return distances


def find_min_moves_parallel(grid, robot_positions, shelter_positions):
    initial_state = tuple(sorted(robot_positions))
    shelters = set(shelter_positions)
    visited = {initial_state}

    neighbors = [(-1,0), (1,0), (0,1), (0,-1)]
    n, m = len(grid), len(grid[0])

    transitions = [{} for _ in neighbors]
    for r in range(n):
        for c in range(m):

            for i, (dr, dc) in enumerate(neighbors):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#':
                    transitions[i][(r,c)] = (nr, nc)
                else:
                    transitions[i][(r,c)] = (r, c)


    def heuristic(state):
        return max(
            (distances.get(pos, math.inf) for pos in state),
            default=0
        )

    distances = get_shelter_distances(grid, shelter_positions)
    # q = deque([(initial_state, 0)])
    q = [(heuristic(initial_state), 0, initial_state)]
    best_cost = {initial_state: 0}

    while q:
        _, num_moves, curr_state = heappop(q)

        if num_moves > best_cost[curr_state]:
            continue

        if all(pos in shelters for pos in curr_state):
            return num_moves

        for transition in transitions:
            next_state = tuple(sorted(transition[pos] for pos in curr_state))

            new_cost = num_moves + 1

            if new_cost < best_cost.get(next_state, math.inf):
                best_cost[next_state] = new_cost

                priority = new_cost + heuristic(next_state)

                heappush(q, (priority, new_cost, next_state))

    raise ValueError("No solution found")



def part_one(text):
    grids = parse(text)
    min_moves = []
    for grid in grids:
        robot_positions, shelter_positions = get_positions(grid)
        min_move = find_min_moves_sync(grid, robot_positions, shelter_positions)
        min_moves.append(min_move)
    return math.prod(min_moves)


def part_two(text):
    grids = parse(text)
    min_moves = []
    for grid in grids:
        robot_positions, shelter_positions = get_positions(grid)
        min_move = find_min_moves_parallel(grid, robot_positions, shelter_positions)
        min_moves.append(min_move)
    return math.prod(min_moves)

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    # text = (Path(__file__).parent / "input-test.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
