from collections import deque
from math import prod

from puzzle import Solution
from utils.matrix import Matrix

_robot = "@"
_shelter = "S"
_wall = "#"


def _preprocess(data: str) -> list[Matrix]:
    return [Matrix(lines.splitlines(), default=_wall) for lines in data.split("\n\n")]


def bfs(start: tuple[int, int], region: Matrix) -> int:
    seen = set()
    queue = deque([(0, start)])
    while queue:
        cnt, point = queue.popleft()
        if point in seen:
            continue
        seen.add(point)
        if region[point] == _shelter:
            return cnt
        for value, neighbour in region.adjacent(point):
            if value == _wall or neighbour in seen:
                continue
            queue.appendleft((cnt + 1, neighbour))
    return -1


def _part1(regions: list[Matrix]) -> int:
    min_steps = []
    for region in regions:
        total = 0
        for robot in region.find(_robot):
            total += bfs(robot, region)
        min_steps.append(total)
    return prod(min_steps)


def _part2(data: str) -> int:
    raise NotImplementedError("Implement part 2")


solution = Solution(
    "Icy Expanse",
    "10",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
