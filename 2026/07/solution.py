from collections import defaultdict, deque
from dataclasses import dataclass, field
from multiprocessing import Value
from pathlib import Path
from platform import node
from typing import Literal


class NodeType:
    EQ = "eq"
    RELATIVE_TO = "rel"
    BETWEEN = "btw"

@dataclass
class EqConstraint:
    location: tuple[int, int]

@dataclass
class RelativeConstraint:
    relative_to: str
    offset: tuple[int, int]

@dataclass
class BetweenConstraint:
    between_node_names: tuple[str, str]

def parse(text):
    lines = text.splitlines()
    results = defaultdict(list)
    for line in lines:
        if "is between" in line:
            parts = line.split(" is between ")
            # print(parts)
            from_node = parts[0]
            btw_nodes = parts[1].split(" and ")
            results[from_node].append(
                BetweenConstraint(between_node_names=(btw_nodes[0], btw_nodes[1]))
            )
        elif "is at" in line:
            parts = line.split(" is at ")
            node = parts[0]
            loc_parts = parts[1].split(',')
            if len(loc_parts) != 2:
                raise ValueError

            loc = (int(loc_parts[0]), int(loc_parts[1]))
            # print(node, loc)
            results[node].append(
                EqConstraint(location=loc)
            )

        elif "from" in line:
            parts = line.split(" is ")
            node = parts[0]

            parts = parts[1].split(" from ")
            loc_parts = parts[0].split(',')
            if len(loc_parts) != 2:
                raise ValueError

            offset = (int(loc_parts[0]), int(loc_parts[1]))
            from_node = parts[1]
            results[node].append(
                RelativeConstraint(relative_to=from_node, offset=offset)
            )

        else:
            raise ValueError("unknown type: " + line)
    return results


def update_node(node_name, condition, locations):
    if isinstance(condition, RelativeConstraint):
        base = condition.relative_to
        dx, dy = condition.offset

        # Forward: base → node
        if base in locations and node_name not in locations:
            x, y = locations[base]
            return node_name, (x + dx, y + dy)

        # Backward: node → base
        if node_name in locations and base not in locations:
            x, y = locations[node_name]
            return base, (x - dx, y - dy)

    elif isinstance(condition, BetweenConstraint):
        a, b = condition.between_node_names

        # Both endpoints known → midpoint
        if a in locations and b in locations and node_name not in locations:
            x1, y1 = locations[a]
            x2, y2 = locations[b]
            return node_name, ((x1 + x2) / 2, (y1 + y2) / 2)

        # Midpoint and B known → A
        if node_name in locations and b in locations and a not in locations:
            x, y = locations[node_name]
            bx, by = locations[b]
            return a, (2*x - bx, 2*y - by)

        # Midpoint and A known → B
        if node_name in locations and a in locations and b not in locations:
            x, y = locations[node_name]
            ax, ay = locations[a]
            return b, (2*x - ax, 2*y - ay)

    return None

def trace_dependencies(name, conditions, locations, depth=0, visited=None):
    if visited is None:
        visited = set()

    indent = "  " * depth

    if name in visited:
        print(f"{indent}{name} (already visited)")
        return

    visited.add(name)

    if name in locations:
        print(f"{indent}{name} = {locations[name]}")
        return

    print(f"{indent}{name} (unresolved)")

    if name not in conditions:
        print(f"{indent}  NO DEFINITION")
        return

    for condition in conditions[name]:
        if isinstance(condition, EqConstraint):
            print(f"{indent}  at {condition.location}")

        elif isinstance(condition, RelativeConstraint):
            print(f"{indent}  offset {condition.offset}")
            trace_dependencies(
                condition.relative_to, conditions, locations,
                depth + 1, visited
            )

        elif isinstance(condition, BetweenConstraint):
            print(f"{indent}  between:")
            for dep in condition.between_node_names:
                trace_dependencies(
                    dep, conditions, locations,
                    depth + 1, visited
                )

def find_references(name, conditions):
    for node_name, node_conditions in conditions.items():
        for condition in node_conditions:
            if isinstance(condition, RelativeConstraint):
                if condition.relative_to == name:
                    print(node_name, condition)

            elif isinstance(condition, BetweenConstraint):
                if name in condition.between_node_names:
                    print(node_name, condition)

from sympy import Symbol, linsolve

def solve(text, target_node):
    conditions = parse(text)

    # Build undirected graph of related locations
    neighbors = defaultdict(set)

    for name, node_conditions in conditions.items():
        for c in node_conditions:
            if isinstance(c, RelativeConstraint):
                deps = (c.relative_to,)
            elif isinstance(c, BetweenConstraint):
                deps = c.between_node_names
            else:
                deps = ()

            for dep in deps:
                neighbors[name].add(dep)
                neighbors[dep].add(name)

    # Find all locations connected to our target
    connected = {target_node}
    stack = [target_node]

    while stack:
        name = stack.pop()

        for other in neighbors[name] - connected:
            connected.add(other)
            stack.append(other)

    # One symbolic variable per location
    names = sorted(connected)
    variables = {name: Symbol(name) for name in names}

    def solve_axis(axis):
        equations = []

        for name in names:
            for c in conditions.get(name, []):
                if isinstance(c, EqConstraint):
                    equations.append(
                        variables[name] - c.location[axis]
                    )

                elif isinstance(c, RelativeConstraint):
                    equations.append(
                        variables[name]
                        - variables[c.relative_to]
                        - c.offset[axis]
                    )

                elif isinstance(c, BetweenConstraint):
                    a, b = c.between_node_names
                    equations.append(
                        2 * variables[name]
                        - variables[a]
                        - variables[b]
                    )

        if not equations:
            raise ValueError("No equations for target")

        solutions = linsolve(
            equations,
            [variables[name] for name in names]
        )

        if not solutions:
            raise ValueError("Inconsistent constraints")

        values = next(iter(solutions))
        value = values[names.index(target_node)]

        if value.free_symbols:
            raise ValueError(
                f"{target_node} cannot be uniquely determined: {value}"
            )

        return value

    return tuple(solve_axis(axis) for axis in (0, 1))

def part_one(text):
    return solve(text, "SHOVEL")

def part_two(text):
    return solve(text, "X")


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print(f"Part one: {part_one(text)}")
    print(f"Part two: {part_two(text)}")
