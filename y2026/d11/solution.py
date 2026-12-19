from dataclasses import dataclass
from collections.abc import Callable

from puzzle import Solution


@dataclass(frozen=True)
class Instruction:
    apply: Callable
    test: Callable

    @classmethod
    def from_string(cls, instruction: str):
        def _valid(v: int) -> bool:
            return True

        test = _valid
        s = instruction.split()
        value = int(s[2]) if s[3] == "-" else int(s[4])

        def _add(acc: int) -> int:
            return acc + value

        def _sub(acc: int) -> int:
            return value - acc

        apply = _sub if s[3] == "-" else _add
        if len(s) > 5:
            cond = int(s[8])

            def _gt(acc: int) -> bool:
                return acc > cond

            def _lt(acc: int) -> bool:
                return acc < cond

            test = _gt if s[7] == ">" else _lt
        return cls(apply, test)


def _preprocess(data: str) -> list[Instruction]:
    return [Instruction.from_string(line) for line in data.splitlines()]


def _part1(instructions: list[Instruction]) -> int:
    acc = 2026
    for ins in instructions:
        if ins.test(acc):
            acc = ins.apply(acc)
    return acc


def _part2(instructions: list[Instruction]) -> int:
    return 0


solution = Solution(
    "Sprawling Warehouse",
    "11",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
