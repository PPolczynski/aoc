from unittest import TestCase, skip

from y2026.d03.solution import solution

s1 = """#...#
.....
.....
.....
#...#"""

s2 = """.#...
....#
.....
#....
...#."""

s3 = """..#..
.....
#...#
.....
..#.."""

s4 = """#.###
.##.#
##.##
.#.#.
.##.#"""

s5 = """#######
#######
#######
#######
#######
#######
#######"""


class TestSolution(TestCase):
    def test_part2(self):

        self.assertEqual(1, solution.part2(s1))
        self.assertEqual(1, solution.part2(s2))
        self.assertEqual(1, solution.part2(s3))
        self.assertEqual(5, solution.part2(s4))
        self.assertEqual(196, solution.part2(s5))
