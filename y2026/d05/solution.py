from dataclasses import dataclass
from enum import Enum
import re

from puzzle import Solution

_re_digits = r"\d+"

_MAX = 9999


class ButtonType(Enum):
    APPEND = 1
    MUL = 2
    DIV = 3
    REPLACE = 4
    OCTAL = 5
    BKSP = 6


@dataclass(frozen=True)
class Button:
    kind: ButtonType
    value: int = 0
    to_replace: int = 0

    def press(self, display: int) -> int:
        if self.kind == ButtonType.APPEND:
            result = display * 10 + self.value
            if result <= _MAX:
                return result
        elif self.kind == ButtonType.MUL:
            result = display * self.value
            if result <= _MAX:
                return result
        elif self.kind == ButtonType.DIV:
            return display // self.value
        elif self.kind == ButtonType.REPLACE:
            return int(str(display).replace(str(self.to_replace), str(self.value)))
        elif self.kind == ButtonType.OCTAL:
            result = int(format(display, "o"))
            if result < _MAX:
                return result
        elif self.kind == ButtonType.BKSP:
            return display // 10
        return display

    @classmethod
    def from_string(cls, s: str) -> "Button":
        if s == "[oct]":
            return cls(ButtonType.OCTAL)
        elif s == "[bksp]":
            return cls(ButtonType.BKSP)
        elif "*" in s:
            return cls(ButtonType.MUL, value=int(re.findall(_re_digits, s)[0]))
        elif "/" in s:
            return cls(ButtonType.DIV, value=int(re.findall(_re_digits, s)[0]))
        elif ">" in s:
            digits = re.findall(_re_digits, s)
            return cls(
                ButtonType.REPLACE, to_replace=int(digits[0]), value=int(digits[1])
            )
        else:
            return cls(ButtonType.APPEND, value=int(re.findall(_re_digits, s)[0]))


def _preprocess(data: str) -> list[Button]:
    return [Button.from_string(s) for s in data.split()]


def _part1(buttons: list[Button]) -> int:
    total = 0
    seen = set()
    curr = [0]
    for _ in range(1, 4):
        nxt = []
        for c in curr:
            for b in buttons:
                val = b.press(c)
                if val in seen:
                    continue
                seen.add(val)
                nxt.append(val)
                total += val
        curr = nxt
    return total


def _part2(buttons: list[Button]) -> int:
    total = 0
    seen = set()
    curr = [0]
    while curr:
        nxt = []
        for c in curr:
            for b in buttons:
                val = b.press(c)
                if val in seen:
                    continue
                seen.add(val)
                nxt.append(val)
                total += val
        curr = nxt
    return total


solution = Solution(
    "Rhythmic Factory",
    "5",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
