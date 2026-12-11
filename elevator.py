import argparse
import logging
from dataclasses import dataclass
from typing import Final


class Elevator:
    """
    Simulates an elevator.

    Attributes:
        start_floor: The starting elevator floor.
        current_floor: The current elevator floor.
        floors_visited: The floors the elevator has visited, in order.
        total_travel_time: The elevator's total travel time.
    """

    SINGLE_FLOOR_TRAVEL_TIME: Final[int] = 10

    start_floor: int
    current_floor: int
    floors_visited: list[int]
    total_travel_time: int

    def __init__(self, start_floor: int = 0, total_travel_time: int = 0) -> None:
        self.start_floor = start_floor
        self.current_floor = start_floor
        self.floors_visited = [start_floor]
        self.total_travel_time = total_travel_time

    def go_to_floor(self, floor: int) -> None:
        """Moves the elevator to the specified floor and updates the total travel time.

        Args:
            floor: The destination floor.
        """
        self.total_travel_time += self.SINGLE_FLOOR_TRAVEL_TIME * abs(
            floor - self.current_floor
        )
        self.floors_visited.append(floor)
        self.current_floor = floor


@dataclass(frozen=True)
class VisitFloorsOutput:
    total_travel_time: int
    floors_visited: list[int]

    def __str__(self) -> str:
        return (
            f"Total travel time: {self.total_travel_time}\n"
            f"Floors visited: {','.join(map(str, self.floors_visited))}"
        )


def configure_logging(level: str) -> None:
    if level == "NONE":
        logging.disable(logging.CRITICAL)
        return

    logging.basicConfig(level=level)


def parse_args(argv: list[str]) -> argparse.Namespace:
    arg_parser = argparse.ArgumentParser()
    subparsers = arg_parser.add_subparsers(dest="command", required=True)

    common_parser = argparse.ArgumentParser(add_help=False)
    common_parser.add_argument(
        "--log-level",
        "-l",
        type=str.upper,
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "NONE"],
        default="NONE",
        help="Log level (default: NONE)",
    )

    visit_floors_parser = subparsers.add_parser(
        "visit_floors",
        parents=[common_parser],
        help="Report total travel time and floors visited in order",
    )

    visit_floors_parser.add_argument(
        "--starting-floor",
        "-s",
        required=False,
        type=int,
        default=0,
        help="The floor the elevator starts on (default: 0)",
    )
    visit_floors_parser.add_argument(
        "--floors-to-visit",
        "-f",
        required=False,
        type=parse_floors,
        default="",
        help="Comma-separated list of floors to visit, e.g. 2,9,1,32 (default: empty)",
    )

    visit_floors_parser.set_defaults(func=visit_floors)

    return arg_parser.parse_args(argv)


def parse_floors(floors: str) -> list[int]:
    """Returns a validated list of floor numbers parsed from input.

    Args:
        floors: Comma-separated floors, e.g. "2,9,1,32".

    Returns:
        List of floors to visit.
    """
    try:
        return [int(x) for x in floors.split(",") if x.strip()]
    except ValueError:
        raise argparse.ArgumentTypeError("expected comma-separated list of integers")


def visit_floors(inputs: argparse.Namespace) -> VisitFloorsOutput:
    """Simulates an elevator visiting the floors specified in the inputs.

    Args:
        inputs: The parsed input arguments.

    Returns:
        Total travel time and floors visited in order.
    """
    elevator = Elevator(inputs.starting_floor)
    for floor in inputs.floors_to_visit:
        elevator.go_to_floor(floor)
    return VisitFloorsOutput(
        total_travel_time=elevator.total_travel_time,
        floors_visited=elevator.floors_visited,
    )


def main(argv: list[str] | None = None) -> None:
    inputs = parse_args(argv)

    configure_logging(inputs.log_level)
    logger = logging.getLogger(__name__)
    logger.info("Starting elevator simulation")

    output = inputs.func(inputs)
    print(output)


if __name__ == "__main__":
    main()
