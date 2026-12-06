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
        7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
        """.strip()

    edges = []
    for line in raw_input.strip().split('\n'):
        from_id, to_ids = line.strip().split('-')
        for to_id in to_ids.strip().split(','):
            edges.append((int(from_id), int(to_id)))
            edges.append((int(to_id), int(from_id)))
    # part 1
    connex = {}
    for from_id, to_id in edges:
        if from_id not in connex:
            connex[from_id] = set()
        connex[from_id] |= {to_id}

    N = int(len(connex)**0.5)
    grid = [[0 for _ in range(N)] for _ in range(N)]
    grid[0][0] = [id for id in connex if len(connex[id]) == 2][0]
    grid[0][1] = [id for id in connex if grid[0][0] in connex[id]][0]
    used = {grid[0][0], grid[0][1]}
    for i in range(2, N):
        grid[0][i] = [id for id in connex[grid[0][i-1]] if id not in used and len(connex[id]) < 4][0]
        used |= {grid[0][i]}
    for j in range(1, N):
        for i in range(N):
            grid[j][i] = [id for id in connex[grid[j - 1][i]] if id not in used][0]
            used |= {grid[j][i]}
    print(grid[N // 2][N // 2])

    # part 2
    positions = {}
    for i, line in enumerate(grid):
        for j, pos in enumerate(line):
            positions[pos] = (N - i - 1, j)
    for i in [1, 2, 3, 2026]:
        print(f'{positions[i][0] + 20},{positions[i][1] + 26}')

if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
