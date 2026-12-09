from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction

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

    x, y = dfs("SHOVEL")
    return f"{x},{y}"


def _preprocess_part2(data: str) -> list[Instruction]:
    # A label can have several instructions; each one contributes an equation.
    return [Instruction.from_string(line) for line in data.splitlines()]


def _part2(data: list[Instruction]) -> tuple[int, int]:
    pivots: dict[str, tuple[dict[str, Fraction], tuple[Fraction, Fraction]]] = {}

    for node in data:
        coefficients = defaultdict(Fraction)
        if node.kind == InstructionKind.KNOWN:
            # 1 A = (x, y)
            coefficients[node.label] = Fraction(1)  # A
            right_hand_side = node.coordinates
        elif node.kind == InstructionKind.DELTA_FROM:
            # A - B = delta
            coefficients[node.label] = Fraction(1)  # A
            coefficients[node.delta_from] -= Fraction(1)  # B
            right_hand_side = node.delta
        elif node.kind == InstructionKind.BETWEEN:
            # 2M - A - B = 0
            coefficients[node.label] = Fraction(2)  # M
            for label in node.between:  # A B
                coefficients[label] -= Fraction(1)
            right_hand_side = (0, 0)
        else:
            raise ValueError("unknown instruction type")

        row = {
            label: coefficient
            for label, coefficient in coefficients.items()
            if coefficient != 0
        }
        rhs_x, rhs_y = map(Fraction, right_hand_side)
        while row:
            # With X last, its pivot equation contains no other variables.
            label = min((name for name in row if name != "X"), default="X")
            factor = row[label]
            if label not in pivots:
                # Divide both sides so the selected label has coefficient 1.
                pivots[label] = (
                    {label: value / factor for label, value in row.items()},
                    (rhs_x / factor, rhs_y / factor),
                )
                break

            pivot, (pivot_x, pivot_y) = pivots[label]
            for dependency, coefficient in pivot.items():
                value = row.get(dependency, Fraction(0)) - factor * coefficient
                if value:
                    row[dependency] = value
                else:
                    row.pop(dependency, None)
            rhs_x -= factor * pivot_x
            rhs_y -= factor * pivot_y

        if not row and (rhs_x != 0 or rhs_y != 0):
            raise ValueError("inconsistent location instructions")

    if "X" not in pivots:
        raise ValueError("X cannot be uniquely determined")

    _, (x, y) = pivots["X"]
    if x.denominator != 1 or y.denominator != 1:
        raise ValueError("X does not have integer coordinates")
    return f"{x.numerator},{y.numerator}"


solution = Solution(
    "Lava Flows",
    "7",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess_part2,
)
