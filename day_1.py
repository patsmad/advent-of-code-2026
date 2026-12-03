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
        57
        57
        55
        57
        76
        78
        57
        45
        43
        78
        43
        76
        43
        78
        57
        45
        57
        76
        43
        43
        76
        """.strip()
    input = list(map(lambda x: int(x.strip()), raw_input.split('\n')))

    # part 1
    c = {}
    for item in input:
        if item not in c:
            c[item] = 0
        c[item] += 1
    top_3 = sorted(c, key=lambda item: c[item], reverse=True)[:3]
    print(top_3[0] * top_3[1] * top_3[2])

    # part 2

    bottom_3 = sorted(c, key=lambda item: c[item])[:3]
    print(bottom_3[0] * bottom_3[1] * bottom_3[2])

if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
