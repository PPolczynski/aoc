from collections import defaultdict, deque
from dataclasses import dataclass
from typing import NamedTuple

from puzzle import Solution
import re

_re_digits = r"\d+"


class Coordinates(NamedTuple):
    x: int
    y: int

    def __str__(self) -> str:
        return f"{self.x},{self.y}"

    def __repr__(self) -> str:
        return str(self)


def _preprocess(data: str) -> dict[set]:
    graph = defaultdict(set)
    for line in data.splitlines():
        digits = re.findall(_re_digits, line)
        label = digits[0]
        for con in digits[1:]:
            graph[label].add(con)
            graph[con].add(label)
    graph.default_factory = None
    return graph


def _part1(graph: dict[set]) -> int:
    edge = ""
    for k, v in graph.items():
        if len(v) == 2:  # exactly two verteces mean that it is an edge of the grid
            edge = k
            break
    previous = set()
    visited = []
    while True:
        visited.append(edge)
        previous = graph[edge] - previous
        if not len(previous):
            break
        edge = list(set.intersection(*[graph[l] for l in previous]) - {edge})[0]
    mid = len(visited) // 2
    return visited[mid]


def _distance(start: str, targets: list[str], graph: dict[set]) -> dict[str, int]:
    found = dict()
    to_find = set(targets)
    seen = set()
    queue = deque([(start, 0)])
    while len(queue):
        label, distance = queue.popleft()
        if label in seen:
            continue
        seen.add(label)
        if label in to_find:
            to_find.remove(label)
            found[label] = distance
            if not len(to_find):
                return found
        for edge in graph[label]:
            if edge not in seen:
                queue.append((edge, distance + 1))
    return found


def _part2(graph: dict[set]) -> int:
    known = ["1", "2", "3"]
    target = "2026"
    corners = [l for l, _ in filter(lambda x: len(x[1]) == 2, graph.items())]
    corner_a = corners[0]
    distance_from_a = _distance(corner_a, known + [target] + corners[1:], graph)
    _, corner_b = min([(distance_from_a[l], l) for l in corners[1:]])
    distance_from_b = _distance(corner_b, known + [target], graph)
    a_to_b = distance_from_a[corner_b]

    def tmp_coordinates(label: str) -> Coordinates:
        x = (distance_from_a[label] - distance_from_b[label] + a_to_b) // 2
        y = distance_from_a[label] - x
        return Coordinates(x, y)

    p1_r = Coordinates(47, 30)
    p1_t = tmp_coordinates("1")
    p2_r = Coordinates(29, 59)
    p2_t = tmp_coordinates("2")
    p3_r = Coordinates(56, 35)
    p3_t = tmp_coordinates("3")
    target_t = tmp_coordinates(target)

    # Anchor label 1
    def transform(
        point: Coordinates, x_sign: int, y_sign: int, swap: bool
    ) -> Coordinates:
        dx = point.x - p1_t.x
        dy = point.y - p1_t.y
        if swap:
            dx, dy = dy, dx
        return Coordinates(p1_r.x + x_sign * dx, p1_r.y + y_sign * dy)

    for swap_axes in [True, False]:
        for x_sign in [1, -1]:
            for y_sign in [1, -1]:
                if (
                    transform(p2_t, x_sign, y_sign, swap_axes) == p2_r
                    and transform(p3_t, x_sign, y_sign, swap_axes) == p3_r
                ):
                    return transform(target_t, x_sign, y_sign, swap_axes)

    raise ValueError("No grid orientation matches the known coordinates")


solution = Solution(
    "Obscured Airfield",
    "6",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
