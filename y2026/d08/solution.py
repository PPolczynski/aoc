import math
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

    def steps_required(self) -> int:
        min_length = self.start + self.length - 1 - len(self.seed)
        return self._get_step_for_index(min_length)

    def _get_step_for_index(self, idx: int):
        return math.ceil((math.sqrt(8 * idx + 1) - 1) / 2)

    def get_char_at(self, idx: int):
        ls = len(self.seed)

        while idx > ls:
            appended_char = idx - ls
            steps = self._get_step_for_index(appended_char)

            prev_len = ls + steps * (steps - 1) // 2
            idx = 2 * steps - (idx - prev_len)

        return self.seed[idx - 1]


def _preprocess(data: str) -> Generator:
    lines = data.splitlines()
    return Generator(
        lines[0].split()[1], int(lines[1].split()[2]), int(lines[2].split()[2])
    )


def _password(generator: Generator):
    return "".join(
        generator.get_char_at(i)
        for i in range(generator.start, generator.start + generator.length)
    )


def _part1(data: Generator) -> str:
    arr = list(data.seed[:])
    print(data.steps_required())
    for step in range(1, data.steps_required() + 1):
        i_end = step - 1 + step
        for i in range(1, step + 1):
            arr.append(arr[i_end - i])
    return "".join(arr[data.start - 1 : data.start + data.length - 1])


def _part2(data: Generator) -> str:
    return _password(Generator(data.seed, data.start + 100000000000000, data.length))


solution = Solution(
    "Word Pass",
    "8",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
