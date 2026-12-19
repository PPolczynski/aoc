from collections import deque
from functools import cache
import heapq
from math import inf, prod

from puzzle import Solution
from utils.matrix import ADJACENT_FIELDS, Matrix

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


def _broadcast_mode(region: Matrix) -> int:
    robots = tuple(region.find(_robot))

    routes = {point: (0, (0, 0)) for point in region.find(_shelter)}
    r_queue = deque(routes)

    def bfs_path(point: tuple[int, int]) -> tuple[int, tuple[int, int]]:
        while point not in routes:
            current = r_queue.popleft()
            distance, _ = routes[current]
            x, y = current
            for value, neighbour in region.adjacent(current):
                if value == _wall or neighbour in routes:
                    continue
                nx, ny = neighbour
                routes[neighbour] = distance + 1, (x - nx, y - ny)
                r_queue.append(neighbour)
        return routes[point]

    @cache
    def move(point: tuple[int, int], direction: tuple[int, int]) -> tuple[int, int]:
        x, y = point
        dx, dy = direction
        target = (x + dx, y + dy)
        return point if region[target] == _wall else target

    def heuristic(positions: tuple[tuple[int, int], ...]) -> int:
        return max((bfs_path(point)[0] for point in positions), default=0)

    best = {robots: 0}
    queue = [(heuristic(robots), 0, robots)]
    while queue:
        lower_bound, steps, positions = heapq.heappop(queue)
        if steps > best[positions]:
            continue
        if (
            lower_bound - steps == 0
        ):  # lower_bound = steps + heuristic. Heurisitic = 0 => all robots are on shelters.
            return steps

        for direction in ADJACENT_FIELDS:
            targets = tuple(move(point, direction) for point in positions)
            next_steps = steps + 1
            if next_steps >= best.get(targets, inf):
                continue
            best[targets] = next_steps
            heapq.heappush(
                queue, (next_steps + heuristic(targets), next_steps, targets)
            )

    return -1


def _part1(regions: list[Matrix]) -> int:
    min_steps = []
    for region in regions:
        total = 0
        for robot in region.find(_robot):
            total += bfs(robot, region)
        min_steps.append(total)
    return prod(min_steps)


def _part2(regions: list[Matrix]) -> int:
    min_steps = []
    for region in regions:
        min_steps.append(_broadcast_mode(region))
    return prod(min_steps)


solution = Solution(
    "Icy Expanse",
    "10",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
