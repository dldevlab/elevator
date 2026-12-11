import unittest

from elevator import Elevator


class TestElevator(unittest.TestCase):
    def setUp(self):
        self.elevator = Elevator()
        self.elevator.current_floor = 1

    def test_go_up(self):
        self.elevator.go_to_floor(5)
        self.assertEqual(self.elevator.current_floor, 5)
        self.assertEqual(
            self.elevator.total_travel_time,
            4 * self.elevator.SINGLE_FLOOR_TRAVEL_TIME,
        )

    def test_go_down(self):
        self.elevator.current_floor = 5
        self.elevator.go_to_floor(2)
        self.assertEqual(self.elevator.current_floor, 2)
        self.assertEqual(
            self.elevator.total_travel_time,
            3 * self.elevator.SINGLE_FLOOR_TRAVEL_TIME,
        )

    def test_negative_floor(self):
        self.elevator.current_floor = 5
        self.elevator.go_to_floor(-2)
        self.assertEqual(self.elevator.current_floor, -2)
        self.assertEqual(
            self.elevator.total_travel_time,
            7 * self.elevator.SINGLE_FLOOR_TRAVEL_TIME,
        )

    def test_multiple_floors(self):
        self.elevator.go_to_floor(4)
        self.elevator.go_to_floor(2)
        self.elevator.go_to_floor(7)
        self.assertEqual(self.elevator.current_floor, 7)
        self.assertEqual(
            self.elevator.total_travel_time,
            10 * self.elevator.SINGLE_FLOOR_TRAVEL_TIME,
        )


if __name__ == "__main__":
    unittest.main()
