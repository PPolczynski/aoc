from collections import Counter

from puzzle import Solution

WAYPOINTS_LIST = ["r", "o", "y", "g", "b", "v"]
START = "r"


def _consturct_waypoints() -> dict[dict[int]]:
    waypoints = dict()
    for idx, w_char in enumerate(WAYPOINTS_LIST):
        current_waypoint = dict()
        i = 1
        for nw_char in WAYPOINTS_LIST[idx + 1 :] + WAYPOINTS_LIST[: idx + 1]:
            current_waypoint[nw_char] = i
            i += 1
        waypoints[w_char] = current_waypoint
    return waypoints


def _distnace_traveled(instructions: str, waypoints: dict[dict[int]]) -> int:
    current = START
    distance = 0
    for ins in instructions[:]:
        distance += waypoints[current][ins]
        current = ins
    return distance


def _rearange_instructions(instructions: str, waypoints: dict[dict[int]]) -> str:
    out = []
    waypoint_cnt = Counter(instructions)
    curr_waypoint = START
    while True:
        distances = sorted(
            [
                (distance, next_waypoint)
                for next_waypoint, distance in waypoints[curr_waypoint].items()
            ],
            reverse=True,
        )
        for idx, d_w in enumerate(distances):
            _, next_waypoint = d_w
            if next_waypoint in waypoint_cnt:
                out.append((next_waypoint, waypoint_cnt[next_waypoint]))
                for candidate_waypoint in distances[idx:]:
                    if candidate_waypoint in waypoint_cnt:
                        curr_waypoint = candidate_waypoint
                        break
        else:
            break
    return "".join(char * count for char, count in out)


def _preprocess(data: str) -> str:
    return data.splitlines()[0]


def _part1(data: str) -> int:
    return _distnace_traveled(data, _consturct_waypoints())


def _part2(data: str) -> int:
    waypoints = _consturct_waypoints()
    return _distnace_traveled(_rearange_instructions(data, waypoints), waypoints)


solution = Solution(
    "Fulminating Farmland",
    "2",
    "2026",
    part1=_part1,
    part2=_part2,
    part1_preprocess=_preprocess,
    part2_preprocess=_preprocess,
)
