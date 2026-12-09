from puzzle import Solution
from utils.matrix import Matrix


def _preprocess(data: str) -> Matrix:
    return Matrix(data.splitlines(), "#")


def _part1(data: Matrix) -> int:
    while True: # this should only recheck the changed ones
        updated = []
        for v, c in data:
            if v != ".":
                continue
            x, y = c
            up = 1 if data[(x, y - 1)] in {"|", "F", "7", "."} else 0
            left = 1 if data[(x - 1, y)] in {"-", "L", "F", "."} else 0
            right = 1 if data[(x + 1, y)] in {"-", "J", "7", "."} else 0
            down = 1 if data[(x, y + 1)] in {"|", "J", "L", "."} else 0
            up_k = 1 if data[(x, y - 1)] in {"|", "F", "7"} else 0
            left_k = 1 if data[(x - 1, y)] in {"-", "L", "F"} else 0
            right_k = 1 if data[(x + 1, y)] in {"-", "J", "7"} else 0
            down_k = 1 if data[(x, y + 1)] in {"|", "J", "L"} else 0
            if up + down + left + right < 2:
                updated.append(c)
                data[c] = "#"
            elif up + down + left + right == 2:
                updated.append(c)
                nv = "."
                if up + down == 2:
                    nv = "|"
                elif left + right == 2:
                    nv = "-"
                elif left + up == 2:
                    nv = "J"
                elif left + down == 2:
                    nv = "7"
                elif right + up == 2:
                    nv = "L"
                elif right + down == 2:
                    nv = "F"
                data[c] = nv
            elif up_k + down_k + left_k + right_k == 2:
                updated.append(c)
                nv = "."
                if up_k + down_k == 2:
                    nv = "|"
                elif left_k + right_k == 2:
                    nv = "-"
                elif left_k + up_k == 2:
                    nv = "J"
                elif left_k + down_k == 2:
                    nv = "7"
                elif right_k + up_k == 2:
                    nv = "L"
                elif right_k + down_k == 2:
                    nv = "F"
                data[c] = nv
        # print("***")
        # print(data)
        # print("***")
        if not len(updated):
            break
    total = 0
    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    for v, c in data:
        if v in times:
            x, y = c
            f = 1 + y + x * 1000
            total += f * times[v]
    return total


def _part2(data: list[str]) -> int:
    raise NotImplementedError("Implement part 2")


solution = Solution(
    "TODO",
    "9",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
