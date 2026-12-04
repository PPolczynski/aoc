from puzzle import Solution

_illegible = "?"


def _preprocess(data: str) -> list[str]:
    return data.splitlines()


def _shortest_instruction(barcode: str) -> int:
    if not len(barcode):
        return 0
    colors = set(barcode)
    if len(colors) == 1:
        return 1
    if _illegible in colors:
        colors.remove(_illegible)
    l, i = len(barcode), len(colors)
    while i < l:
        pattern = dict()
        for idx, color in enumerate(barcode[:]):
            if color == _illegible:
                continue
            p_i = idx % i
            if p_i not in pattern:
                pattern[p_i] = color
            elif color != pattern[p_i]:
                break
        else:
            return i
        i += 1
    return i


def _part1(data: list[str]) -> int:
    return sum([_shortest_instruction(d) for d in data])


def _part2(data: list[str]) -> int:
    return _shortest_instruction("".join(data))


solution = Solution(
    "Perilous Pier",
    "4",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
