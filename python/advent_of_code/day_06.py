import operator

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  """


def parse_numbers(input_data: str) -> tuple[list[list[str]], list[str]]:
    numbers = []
    operators = []

    lines = input_data.splitlines()
    start_indices = [i for i, c in enumerate(lines[-1]) if c != ' ']
    for i in range(len(start_indices)):
        numbers.append([])
        start_index = start_indices[i]
        next_index = start_indices[i + 1] if i + 1 < len(start_indices) else len(lines[0]) + 1
        operators.append(lines[-1][start_index])
        for line in lines[:-1]:
            numbers[-1].append(line[start_index : next_index - 1])

    return numbers, operators


def apply(all_numbers: list[list[int]], operators: list[str]) -> int:
    total = 0
    for numbers, operator_str in zip(all_numbers, operators, strict=True):
        result = 0 if operator_str == '+' else 1
        op = operator.add if operator_str == '+' else operator.mul
        for number in numbers:
            result = op(result, number)
        total += result
    return total


def part1(input_data: str) -> int:
    numbers, operators = parse_numbers(input_data)
    numbers = [[int(v) for v in row] for row in numbers]
    return apply(numbers, operators)


def part2(input_data: str) -> int:
    inputs, operators = parse_numbers(input_data)
    inputs = [cephalopod_magic(i) for i in inputs]
    return apply(inputs, operators)


def cephalopod_magic(numbers: list[str]) -> list[int]:
    new_numbers = []
    max_length = max(len(number) for number in numbers)
    for i in range(max_length):
        s = ''
        for number in numbers:
            s += list(reversed(number))[i]
        new_numbers.append(int(s))
    return new_numbers


if __name__ == '__main__':
    DAY = 6

    assert part1(EXAMPLE) == 4277556
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 3263827
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
