import unittest
from demo import ROUTE, simulate, step


class MotionTest(unittest.TestCase):
    def test_replay(self):
        path = simulate(ROUTE)
        self.assertEqual(path[-1], (3, 5))
        self.assertEqual(len(set(path)), 9)

    def test_wall_and_boundary(self):
        self.assertEqual(step((0, 2), "R"), (0, 2))
        self.assertEqual(step((0, 0), "U"), (0, 0))

    def test_unknown_command(self):
        with self.assertRaises(ValueError):
            simulate("DRX")
