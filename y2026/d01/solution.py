from puzzle import Solution


def _preprocess(data: str) -> list[str]:
    return data.splitlines()


def _part1(data: list[str]) -> int:
    raise NotImplementedError("Implement part 1")


def _part2(data: list[str]) -> int:
    raise NotImplementedError("Implement part 2")


solution = Solution(
    "TODO",
    "1",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
