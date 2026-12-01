from puzzle import Solution
from collections import Counter
import heapq
import math

def _preprocess(data: str) -> list[str]:
    return data.splitlines()


def _part1(data: list[str]) -> int:
    heap = [(cnt, item) for item, cnt in Counter(data).items()]
    heapq.heapify(heap)
    return math.prod([int(item) for _, item in heapq.nlargest(3, heap)])


def _part2(data: list[str]) -> int:
    heap = [(cnt, item) for item, cnt in Counter(data).items()]
    heapq.heapify(heap)
    return math.prod([int(item) for _, item in heapq.nsmallest(3, heap)])


solution = Solution(
    "TODO",
    "1",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
