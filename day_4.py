import argparse
from get_input import get_input
import re

def day_num() -> int:
    return int(re.search(r'.*day_([0-9]*)\.py', __file__).group(1))

day: int = day_num()


def check(i, instruction):
    out = {}
    for idx, command in enumerate(instruction):
        if command != '?':
            if (idx + 1) % i in out and out[(idx + 1) % i] != command:
                return False
            out[(idx + 1) % i] = command
    return True

def convert(instruction):
    for i in range(1, len(instruction) + 1):
        if check(i, instruction):
            return i


def run(test: bool) -> None:
    if not test:
        raw_input: str = get_input(day)
    else:
        raw_input: str = """
        rgbrgbrgbr
        ?rv
        o??v???y
        ??bg?v??
        ??b?????
        ???
        """.strip()

    instructions = [line.strip() for line in raw_input.strip().split('\n')]
    # part 1
    s = 0
    for instruction in instructions:
        s += convert(instruction)
    print(s)

    # part 2
    instruction = ''.join([c for line in raw_input.strip().split('\n') for c in line.strip()])
    print(convert(instruction))


if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
