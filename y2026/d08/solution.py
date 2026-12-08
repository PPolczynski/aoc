from typing import NamedTuple

from puzzle import Solution

class Generator(NamedTuple):
    seed: str
    start: int
    length: int

    def __str__(self) -> str:
        return f"{self.seed},{self.start},{self.length}"

    def __repr__(self) -> str:
        return str(self)

def _preprocess(data: str) -> Generator:
    l= data.splitlines()
    return Generator(l[0].split()[1], int(l[1].split()[2]), int(l[2].split()[2]))


def _part1(data: Generator) -> int:
    arr = list(data.seed[:])
    len_to_generate = data.start +  data.length
    step = 1
    while len(arr) < len_to_generate:
        i_end = step - 1 + step
        for i in range(1, step + 1):
            arr.append(arr[i_end - i])
        step += 1
    return "".join(arr[data.start -1:data.start+data.length -1])


def _part2(data: Generator) -> int:
    return 0


solution = Solution(
    "TODO",
    "8",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
