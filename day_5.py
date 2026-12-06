import argparse
from get_input import get_input
import re

def day_num() -> int:
    return int(re.search(r'.*day_([0-9]*)\.py', __file__).group(1))

day: int = day_num()

class microwave:
    def press(self, curr_state, button):
        if re.match(r'\[[0-9]*\]', button):
            return self.append(curr_state, re.findall(r'\[([0-9]*)\]', button)[0])
        if re.match(r'\[\*[0-9]*\]', button):
            return self.multiply(curr_state, re.findall(r'\[\*([0-9]*)\]', button)[0])
        if re.match(r'\[/[0-9]*\]', button):
            return self.divide(curr_state, re.findall(r'\[/([0-9]*)\]', button)[0])
        if re.match(r'\[[0-9]*->[0-9]*\]', button):
            from_num, to_num = re.findall(r'\[([0-9]*)->([0-9]*)\]', button)[0]
            return self.transform(curr_state, from_num, to_num)
        if button == '[oct]':
            return self.oct(curr_state)
        if button == '[bksp]':
            return self.bksp(curr_state)

    def append(self, curr_state: int, num: str) -> int:
        return int(str(curr_state) + num)

    def multiply(self, curr_state: int, num: str) -> int:
        return curr_state * int(num)

    def divide(self, curr_state: int, num: str) -> int:
        return curr_state // int(num)

    def transform(self, curr_state: int, from_num: str, to_num: str) -> int:
        return int(str(curr_state).replace(from_num, to_num))

    def oct(self, curr_state: int) -> int:
        return int(str(oct(curr_state))[2:])

    def bksp(self, curr_state: int) -> int:
        if len(str(curr_state)) == 1:
            return 0
        else:
            return int(str(curr_state)[:-1])

def run(test: bool) -> None:
    if not test:
        raw_input: str = get_input(day)
    else:
        raw_input: str = """
        [9] [*9] [/2] [1->9] [oct] [bksp]
        """.strip()

    instructions = raw_input.strip().split(' ')
    m = microwave()
    # part 1
    outputs = set()
    for i in range(len(instructions)):
        for j in range(len(instructions)):
            for k in range(len(instructions)):
                outputs |= {m.press(m.press(m.press(0, instructions[i]), instructions[j]), instructions[k])}
    print(sum(outputs))

    # part 2
    queue = [(0, instruction) for instruction in instructions]
    outputs = {0}
    while len(queue) > 0:
        curr_state, instruction = queue.pop(0)
        new_state = m.press(curr_state, instruction)
        if len(str(new_state)) <= 4 and new_state not in outputs:
            outputs |= {new_state}
            queue += [(new_state, instruction) for instruction in instructions]
    print(sum(outputs))


if __name__ == '__main__':
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args: argparse.Namespace = parser.parse_args()
    run(args.test)
