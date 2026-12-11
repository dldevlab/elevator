# Elevator Simulator
#### Simulates an elevator traveling between numbered floors. The single-floor travel time is 10.

## Usage
#### Requires Python 3.11+

### Visit a sequence of floors in order from a specified starting floor:
```console
python3 elevator.py visit_floors --starting-floor=12 --floors-to-visit=2,9,1,32
```

### Output:
```text
Total travel time: 560
Floors visited: 12,2,9,1,32
```

### Arguments:
```text
-s, --starting-floor   The floor the elevator starts on (default: 0)
-f, --floors-to-visit  Comma-separated list of floors to visit, e.g. 2,9,1,32 (default: empty)
-l, --log-level        Log level (default: NONE)
-h, --help             Show the help message and available options
```

## Unit tests
```console
python3 -m unittest
```

## Assumptions
- All floors are identified with integers.
- The default starting floor number is 0.
- The default total travel time for a new elevator instance is 0.
- Total travel time does not include time spent stopped at a floor.
- Total travel time does not include time spent switching directions (e.g. switching from moving up to moving down).
- Single-floor travel time is the same for all floors.
- The floors-to-visit argument is optional; if not supplied, visit_floors returns 0 for total travel time.
- A sequence of the same floor number is valid input and output.

## Features not implemented
- An option to include time spent stopped at each floor in the total travel time.
- An option to allow for varying single-floor travel times (e.g. travel time 10 from floor 0 to 1, travel time 8 from floor 1 to 2, etc.).
- Floor number validation (e.g. return an error if an input floor number is outside min/max values).
- An option to specify a floor to return to after visiting each floor in the provided list.
- Simulation of elevator malfunction (e.g. stopping between floors).
- Make printing output optional.

