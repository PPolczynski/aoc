from dataclasses import dataclass
from collections.abc import Callable
from enum import StrEnum

from puzzle import Solution
from utils.range import Range


class Operation(StrEnum):
    ADD = "+"
    SUBTRACT = "-"
    GREATER_THAN = ">"
    LESS_THAN = "<"


PI = 2026


@dataclass(frozen=True)
class Instruction:
    apply: Callable
    test: Callable

    @classmethod
    def from_string(cls, instruction: str):

        def _valid(v: int) -> bool:
            return True

        test = _valid
        _, _, lhs, op, rhs, *condition = instruction.split()
        operation = Operation(op)
        value = int(lhs) if operation is Operation.SUBTRACT else int(rhs)

        def _add(acc: int) -> int:
            return acc + value

        def _sub(acc: int) -> int:
            return value - acc

        apply = _sub if operation is Operation.SUBTRACT else _add
        if condition:
            _, _, comp, treshold = condition
            treshold = int(treshold)

            def _gt(acc: int) -> bool:
                return acc > treshold

            def _lt(acc: int) -> bool:
                return acc < treshold

            test = _gt if Operation(comp) is Operation.GREATER_THAN else _lt
        return cls(apply, test)


def _preprocess(data: str) -> list[Instruction]:
    return [Instruction.from_string(line) for line in data.splitlines()]


def _part1(instructions: list[Instruction]) -> int:
    acc = PI
    for ins in instructions:
        if ins.test(acc):
            acc = ins.apply(acc)
    return acc


@dataclass(frozen=True)
class ReverseInstruction:
    operation: Operation
    value: int
    comparison: Operation | None = None
    threshold: int | None = None

    @classmethod
    def from_string(cls, instruction: str) -> "ReverseInstruction":
        _, _, lhs, op, rhs, *condition = instruction.split()
        operation = Operation(op)
        value = int(rhs if operation is Operation.ADD else lhs)
        if not condition:
            return cls(operation, value)
        _, _, comp, threshold = condition
        return cls(operation, value, Operation(comp), int(threshold))

    def reverse(self, interval: Range) -> list[Range]:
        start, end = interval.start, interval.end
        if self.operation is Operation.ADD:
            next_start, next_end = start - self.value, end - self.value
        else:
            next_start, next_end = self.value - end, self.value - start

        if self.threshold is None:
            return [Range(next_start, next_end)]

        if self.comparison is Operation.LESS_THAN:
            executed = (next_start, min(next_end, self.threshold - 1))
            skipped = (max(start, self.threshold), end)
        else:
            executed = (max(next_start, self.threshold + 1), next_end)
            skipped = (start, min(end, self.threshold))
        return [Range(s, e) for s, e in [executed, skipped] if s <= e]


def _preprocess_part2(data: str) -> list[ReverseInstruction]:
    return [ReverseInstruction.from_string(line) for line in data.splitlines()]


def _part2(instructions: list[ReverseInstruction]) -> int:
    ranges = [Range(PI, PI)]
    for instruction in reversed(instructions):
        ranges = Range.simplify_ranges(
            [
                predecessor
                for interval in ranges
                for predecessor in instruction.reverse(interval)
            ],
            join_adjacent=True,
        )
    return sum(map(len, ranges))


solution = Solution(
    "Sprawling Warehouse",
    "11",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess_part2,
)
