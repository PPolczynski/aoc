from puzzle import Solution
from collections import Counter
import heapq
import math


def _preprocess(data: str) -> list[str]:
    return data.splitlines()


def _part1(data: list[str]) -> int:
    items = [(cnt, item) for item, cnt in Counter(data).items()]
    return math.prod([int(item) for _, item in heapq.nlargest(3, items)])


def _part2(data: list[str]) -> int:
    items = [(cnt, item) for item, cnt in Counter(data).items()]
    return math.prod([int(item) for _, item in heapq.nsmallest(3, items)])


solution = Solution(
    "Dusty Shed",
    "1",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
