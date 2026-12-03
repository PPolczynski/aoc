from puzzle import Solution
from utils.matrix import Matrix

_EDGES = [(1, 0), (0, 1), (1, 1)]
_TREE = "#"


def _preprocess(data: str) -> list[str]:
    return Matrix(data.splitlines(), ".")


def _part1(data: Matrix) -> int:
    width = data.len_x
    height = data.len_y
    c_x, c_y = 0, 0
    cnt = 0
    while True:
        if data[(c_x, c_y)] == _TREE:
            m = min(width - c_x, height - c_y)
            i = 1
            while i < m:
                if all(
                    data[(c_x + i * d_x, c_y + i * d_y)] == _TREE for d_x, d_y in _EDGES
                ):
                    cnt += 1
                i += 1
        if c_x + 1 < width:
            c_x += 1
        elif c_y + 1 < height:
            c_y += 1
            c_x = 0
        else:
            break
    return cnt


def _part2(data: Matrix) -> int:
    width = data.len_x
    height = data.len_y
    c_x, c_y = 0, 0
    cnt = 0
    while True:
        if data[(c_x, c_y)] == _TREE:
            m = max(width - c_x, height - c_y)
            i = 1
            while i < m:
                r = 0
                while r < i:
                    ir = i - r
                    d2 = (c_x + ir * 1, c_y + ir * 0 + r)
                    d3 = (c_x + ir * 1 - r, c_y + ir * 1 + r)
                    d4 = (c_x + ir * 0 - r, c_y + ir * 1)
                    if all(data[c] == _TREE for c in [d2, d3, d4]):
                        cnt += 1
                    r += 1
                i += 1
        if c_x + 1 < width:
            c_x += 1
        elif c_y + 1 < height:
            c_y += 1
            c_x = 0
        else:
            break
    return cnt


solution = Solution(
    "Foggy Forest",
    "3",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
