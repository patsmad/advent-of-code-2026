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
        #######
#######
#######
#######
#######
#######
#######
        """.strip()
    input_map = [line.strip() for line in raw_input.strip().split('\n')]
    width = len(input_map[0])
    height = len(input_map)
    # part 1
    count = 0
    for idx in range(height):
        for jdx in range(width):
            if input_map[idx][jdx] == '#':
                for kdx in range(1, min(height - idx, width - jdx)):
                    if input_map[idx + kdx][jdx] == '#' and input_map[idx][jdx + kdx] == '#' and input_map[idx + kdx][jdx + kdx] == '#':
                        count += 1
    print(count)

    # part 2
    for idx in range(height):
        for jdx in range(width):
            if input_map[idx][jdx] == '#':
                for di in range(1, height - idx):
                    for dj in range(1, width - jdx):
                        if (jdx - di >= 0 and idx + di + dj < height and
                                input_map[idx + di][jdx + dj] == '#' and input_map[idx + dj][jdx - di] == '#' and input_map[idx + di + dj][jdx - di + dj] == '#'):
                            count += 1
    print(count)

if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
