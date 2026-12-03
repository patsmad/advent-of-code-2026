import argparse
from get_input import get_input
import re

def day_num() -> int:
    return int(re.search(r'.*day_([0-9]*)\.py', __file__).group(1))

day: int = day_num()

def run(test: bool) -> None:
    if not test:
        raw_input: str = get_input(day)
    else:
        raw_input: str = """
        rybryb
        """.strip()

    instructions = raw_input.strip()

    waypoints = {i: idx for idx, i in enumerate('roygbv')}
    # part 1
    curr_idx = 0
    for instruction in instructions:
        curr_idx += ((waypoints[instruction] - curr_idx % 6 - 1) + 6) % 6 + 1
    print(curr_idx)

    order = {i: idx for idx, i in enumerate('rvbgyo')}
    # part 2
    sorted_instructions = ''.join(sorted(instructions, key=lambda x: order[x]))
    curr_idx = 0
    for instruction in sorted_instructions:
        curr_idx += ((waypoints[instruction] - curr_idx % 6 - 1) + 6) % 6 + 1
    print(curr_idx)

if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
