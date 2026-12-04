from collections.abc import Iterator
from itertools import permutations, product

from puzzle import Solution

_COLORS = ["r", "o", "y", "g", "b", "v"]
_illegible = "?"


def _preprocess(data: str) -> list[str]:
    return data.splitlines()


def _color_combinations(length: int, colors_set: list[str]) -> Iterator[str]:
    for colors in product(colors_set, repeat=length):
        yield "".join(colors)


def _is_divisor(string1: str, string2: str) -> bool:
    repeats = (len(string2) + len(string1) - 1) // len(string1)
    candidate = (string1 * repeats)[: len(string2)]
    return _is_equal(candidate, string2)


def _shortest_instruction(barcode: str) -> int:
    if not len(barcode):
        return 0
    colors = set(barcode)
    if len(colors) == 1:
        return 1
    if _illegible in colors:
        colors.remove(_illegible)

    l = len(barcode)
    i = 1
    while i < l:
        for c in _color_combinations(i, list(colors)):
            if _is_divisor(c, barcode):
                return i
        i += 1
    return i


def _is_equal(candidate: str, barcode: str) -> bool:
    return len(candidate) == len(barcode) and all(
        c1 == c2 or c2 == _illegible for c1, c2 in zip(candidate, barcode)
    )


def _part1(data: list[str]) -> int:
    out = []
    for d in data:
        i = _shortest_instruction(d)
        out.append(i)
    return sum(out)  # sum([_shortest_instruction(d) for d in data])


def _part2(data: list[str]) -> int:
    return 0


solution = Solution(
    "Perilous Pier",
    "4",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
