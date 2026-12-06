from collections import defaultdict

from puzzle import Solution
import re

_re_digits = r"\d+"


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


def _part2(graph: dict[list[str]]) -> int:
    raise NotImplementedError()


solution = Solution(
    "TODO",
    "6",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
