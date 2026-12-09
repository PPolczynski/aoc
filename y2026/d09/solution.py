from puzzle import Solution
from utils.matrix import Matrix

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


def _deduce(data: Matrix) -> list[tuple[int, int]]:
    pending = data.find(_damaged_trace)
    to_visit = set(pending)
    changed = []
    while pending:
        next_pending = []
        for position in pending:
            to_visit.remove(position)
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

            if len(possible) < 2:
                trace = _obstruction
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

    return changed


def _part1(data: Matrix) -> int:
    _deduce(data)
    return calculate_time(data)


def _part2(data: list[str]) -> int:
    # _deduce(data)
    # start = (0,0)
    # for v,c in data:
    #     if v in _times:
    #         start = c
    #         break
    # else:
    #     raise "bad"

    # seen = set()
    # def dfs(current: tuple[int, int]):
    #     if current in seen:
    #         return
    #     elif data[current] in _times:
    return 0


solution = Solution(
    "TODO",
    "9",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
