from puzzle import Solution
from utils.matrix import Matrix
from itertools import combinations

_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
_neighbors = (
    ("up", 0, -1, {"|", "F", "7"}),
    ("down", 0, 1, {"|", "J", "L"}),
    ("left", -1, 0, {"-", "L", "F"}),
    ("right", 1, 0, {"-", "J", "7"}),
)
_connecting = {
    ("up", "down"): "|",
    ("left", "right"): "-",
    ("up", "left"): "J",
    ("down", "left"): "7",
    ("up", "right"): "L",
    ("down", "right"): "F",
}
_directions = {trace: directions for directions, trace in _connecting.items()}
_damaged_trace = "."
_obstruction = "#"


def _preprocess(data: str) -> Matrix:
    return Matrix(data.splitlines(), _obstruction)


def calculate_time(data: Matrix) -> int:
    total = 0
    for v, c in data:
        if v in _times:
            x, y = c
            f = 1 + y + x * 1000
            total += f * _times[v]
    return total


def _possible_and_valid(
    data: Matrix, position: tuple[int, int]
) -> tuple[list[str], list[str]]:
    x, y = position
    possible = []
    valid = []

    for direction, dx, dy, valid_conecting in _neighbors:
        neighbor = data[x + dx, y + dy]
        if neighbor in valid_conecting:
            valid.append(direction)
        elif neighbor != _damaged_trace:
            continue
        possible.append(direction)
    return possible, valid


def _deduce(data: Matrix) -> tuple[list[tuple[int, int]]]:
    pending = data.find(_damaged_trace)
    created_obstruction = False
    to_visit = set(pending)
    changed = []
    while pending:
        next_pending = []
        for position in pending:
            to_visit.remove(position)
            possible, valid = _possible_and_valid(data, position)

            if len(possible) < 2:
                trace = _obstruction
                created_obstruction = True
            elif len(possible) == 2:
                trace = _connecting[tuple(possible)]
            elif len(valid) == 2:
                trace = _connecting[tuple(valid)]
            else:
                continue

            data[position] = trace
            changed.append(position)

            for neighbor, neighbor_position in data.adjacent(position):
                if neighbor == _damaged_trace and neighbor_position not in to_visit:
                    next_pending.append(neighbor_position)
                    to_visit.add(neighbor_position)
        pending = next_pending

    return changed, created_obstruction


def _valid(data: Matrix) -> bool:
    seen = set()

    for trace, start in data:
        if trace in {_damaged_trace, _obstruction} or start in seen:
            continue

        stack = [(start, None)]
        while stack:
            current, previous = stack.pop()
            if current in seen:  # loops
                return False
            seen.add(current)

            x, y = current
            directions = _directions[data[current]]
            for direction, dx, dy, connecting_traces in _neighbors:
                if direction not in directions:
                    continue

                neighbor = (x + dx, y + dy)
                if (
                    neighbor != previous and data[neighbor] in connecting_traces
                ):  # only follows explore traces
                    stack.append((neighbor, current))

    return True


def _is_single_loop(data: Matrix) -> bool:
    traces = set()
    for trace, position in data:
        if trace == _damaged_trace:
            return False
        if trace in _directions:
            traces.add(position)

    if not traces:
        return False

    seen = set()
    stack = [list(traces)[0]]
    while stack:
        position = stack.pop()
        if position in seen:
            continue
        seen.add(position)

        x, y = position
        for direction, dx, dy, connecting_traces in _neighbors:
            if direction in _directions[data[position]]:
                neighbor = (x + dx, y + dy)
                if data[neighbor] not in connecting_traces:
                    return False
                stack.append(neighbor)

    return seen == traces


def _part1(data: Matrix) -> int:
    _deduce(data)
    return calculate_time(data)


def _part2(data: Matrix) -> int:
    _deduce(data)
    pending = [
        (len(possible), len(valid), position)
        for position in data.find(_damaged_trace)
        for possible, valid in [_possible_and_valid(data, position)]
    ]
    pending.sort(key=lambda item: (item[0], -item[1]))

    def backtrack(i: int) -> bool:
        while i < len(pending) and data[pending[i][2]] != _damaged_trace:
            i += 1

        if i >= len(pending):
            return _is_single_loop(data)

        _, _, position = pending[i]
        if not _valid(data):
            return False

        possible, valid = _possible_and_valid(data, position)
        required = set(valid)
        for directions in combinations(possible, 2):
            if not required.issubset(directions):
                continue
            trace = _connecting[tuple(directions)]
            data[position] = trace
            changed, created_obstruction = _deduce(data)
            if not created_obstruction:
                found = backtrack(i + 1)
                if found:
                    return True
            data.apply(changed, _damaged_trace)
            data[position] = _damaged_trace
        return False

    result = backtrack(0)
    if not result:
        return 0
    return calculate_time(data)


solution = Solution(
    "Peaceful Parlor",
    "9",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
