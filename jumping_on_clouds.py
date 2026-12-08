"""Find the fewest jumps across safe clouds in a binary sequence."""

import argparse
from collections.abc import Sequence


def minimum_jumps(clouds: Sequence[int]) -> int:
    """Return the minimum jumps using steps of one or two safe clouds.

    Safe clouds are 0 and unsafe clouds are 1. The route must start and end
    on a safe cloud. Raise ValueError if the route is invalid or impossible.
    """
    if not clouds or any(cloud not in (0, 1) for cloud in clouds):
        raise ValueError("The route must contain only 0 and 1 and cannot be empty.")
    if clouds[0] != 0 or clouds[-1] != 0:
        raise ValueError("The first and last clouds must be safe (0).")

    position = jumps = 0
    while position < len(clouds) - 1:
        if position + 2 < len(clouds) and clouds[position + 2] == 0:
            position += 2
        elif clouds[position + 1] == 0:
            position += 1
        else:
            raise ValueError("The destination cannot be reached safely.")
        jumps += 1
    return jumps


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clouds", help="sequence of 0 (safe) and 1 (unsafe), e.g. 0010010")
    args = parser.parse_args()
    if not args.clouds or any(cloud not in "01" for cloud in args.clouds):
        parser.error("The route must contain only 0 and 1 and cannot be empty.")
    try:
        print(minimum_jumps([int(cloud) for cloud in args.clouds]))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
