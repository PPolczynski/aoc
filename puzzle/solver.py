from enum import IntFlag
import sys
import time
import traceback

from .event import Event
from .solution import Solution


class ExitStatus(IntFlag):
    SUCCESS = 0
    EXECUTION_FAILURE = 1
    INVALID_SELECTION = 2


class Solver:
    def __init__(self, client):
        self._client = client
        self._events = {}

    def register(self, event: Event):
        self._events[event.get_year()] = event

    def solve(self, year: str | None = None, day: str | None = None) -> ExitStatus:
        if day and not year:
            print("error: day selection requires a year", file=sys.stderr)
            return ExitStatus.INVALID_SELECTION

        if not year and not day:
            status = ExitStatus.SUCCESS
            for y in sorted(self._events.keys()):
                status |= self._solve_year(self._events[y])
            return status

        if year not in self._events:
            print(f"error: year {year} not implemented", file=sys.stderr)
            return ExitStatus.INVALID_SELECTION

        y = self._events[year]
        if not day:
            return self._solve_year(y)

        d = y.get_day(day)
        if d is None:
            print(f"error: day {day} in year {year} not implemented", file=sys.stderr)
            return ExitStatus.INVALID_SELECTION

        print(f"Year {year}")
        return self._solve_day(d)

    def _solve_year(self, event: Event) -> ExitStatus:
        print(f"Year {event.get_year()}")
        status = ExitStatus.SUCCESS
        for d in event.get_solutions():
            status |= self._solve_day(d)
        return status

    def _solve_day(self, day: Solution) -> ExitStatus:
        d, y = day.date()
        input_data = self._client.get(y, d)
        if input_data is None:
            return ExitStatus.EXECUTION_FAILURE

        input_data = self._normalize(input_data)
        print(f"Day {d}: {day.subject()}")
        part1_status = self._solve_part("Part 1", input_data, day.part1)
        part2_status = self._solve_part("Part 2", input_data, day.part2)
        return part1_status | part2_status

    @staticmethod
    def _solve_part(name: str, input_data: str, part_func) -> ExitStatus:
        start = time.time()
        try:
            value = part_func(input_data)
            duration = time.time() - start
            print(f"[{name}]: {value} time: {duration:.6f}s")
            return ExitStatus.SUCCESS
        except Exception as e:
            print(f"[{name}] error: {e}", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
            return ExitStatus.EXECUTION_FAILURE

    @staticmethod
    def _normalize(i: str) -> str:
        return i  # .replace(""").strip("")
