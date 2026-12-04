from unittest import TestCase, skip

from y2026.d04.solution import (
    _is_divisor,
    _is_equal,
    _shortest_instruction,
)


class TestSolution(TestCase):
    def test_is_divisor(self):
        self.assertFalse(_is_divisor("rrbvv", "??bvvo?g"))

    def test_is_equal(self):
        self.assertTrue(_is_equal("r", "r"))
        self.assertTrue(_is_equal("r?", "r?"))
        self.assertTrue(_is_equal("?", "?"))
        self.assertTrue(_is_equal("rr", "rr"))
        self.assertFalse(_is_equal("r", "b"))
        self.assertFalse(_is_equal("rb", "br"))

    def test_shortest_instruction(self):
        self.assertEqual(6, _shortest_instruction("??bvvo?g"))
        self.assertEqual(4, _shortest_instruction("??bg?v??"))
        self.assertEqual(3, _shortest_instruction("rgbrgbrgbr"))
        self.assertEqual(2, _shortest_instruction("vrv"))
        self.assertEqual(2, _shortest_instruction("?rv"))
        self.assertEqual(5, _shortest_instruction("o??v???y"))
        self.assertEqual(4, _shortest_instruction("??bg?v??"))
        self.assertEqual(1, _shortest_instruction("??b?????"))
        self.assertEqual(1, _shortest_instruction("???"))
        self.assertEqual(0, _shortest_instruction(""))  # illegal i guess?

