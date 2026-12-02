from unittest import TestCase, skip

from y2026.d02.solution import _distnace_traveled, _consturct_waypoints, solution


class TestSolution(TestCase):
    def test_distnace_traveled(self):
        waypoints = _consturct_waypoints()
        self.assertEqual(_distnace_traveled("obbvb", waypoints), 16)
        self.assertEqual(_distnace_traveled("roygbv", waypoints), 11)
        self.assertEqual(_distnace_traveled("vbgyor", waypoints), 30)
        self.assertEqual(_distnace_traveled("vvvvvv", waypoints), 35)
