from dataclasses import dataclass
from enum import Enum

from puzzle import Solution


class InstructionKind(Enum):
    KNOWN = 1
    DELTA_FROM = 2
    BETWEEN = 3


@dataclass
class Instruction:
    label: str
    kind: InstructionKind
    coordinates: tuple[int, int] = None
    delta: tuple[int, int] = None
    delta_from: str = ""
    between: list[str] = None

    @classmethod
    def from_string(cls, s: str):
        splitted = s.split()
        if splitted[2] == "at":
            return Instruction(
                splitted[0],
                InstructionKind.KNOWN,
                tuple(map(int, splitted[3].split(","))),
            )
        elif splitted[2] == "between":
            return Instruction(
                splitted[0], InstructionKind.BETWEEN, between=[splitted[3], splitted[5]]
            )
        else:
            return Instruction(
                splitted[0],
                InstructionKind.DELTA_FROM,
                delta=tuple(map(int, splitted[2].split(","))),
                delta_from=splitted[4],
            )


def _preprocess(data: str) -> dict[Instruction]:
    d = dict()
    for line in data.splitlines():
        i = Instruction.from_string(line)
        d[i.label] = i
    return d


def _part1(data: dict[Instruction]) -> tuple[int, int]:
    nodes = data.copy()

    def dfs(label: str) -> tuple[int, int]:
        node = nodes[label]
        if node.kind == InstructionKind.KNOWN:
            return node.coordinates
        elif node.kind == InstructionKind.DELTA_FROM:
            x1, y1 = dfs(node.delta_from)
            dx, dy = node.delta
            coordinates = (x1 + dx, y1 + dy)
            node.kind = InstructionKind.KNOWN
            node.coordinates = coordinates
            return coordinates
        elif node.kind == InstructionKind.BETWEEN:
            x1, y1 = dfs(node.between[0])
            x2, y2 = dfs(node.between[1])
            midpoint = ((x1 + x2) // 2, (y1 + y2) // 2)
            node.kind = InstructionKind.KNOWN
            node.coordinates = midpoint
            return midpoint
        raise ValueError("unknown instruction type")

    return dfs("SHOVEL")


def _part2(data: dict[Instruction]) -> int:
    return 0


solution = Solution(
    "Lava Flows",
    "7",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
