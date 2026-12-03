from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """987654321111111
811111111111119
234234234234278
818181911112111"""


def part1(input_data: str) -> int:
    banks = [list(map(int, line)) for line in input_data.splitlines()]
    return sum(max_joltage(bank, 2) for bank in banks)


def part2(input_data: str) -> int:
    banks = [list(map(int, line)) for line in input_data.splitlines()]
    return sum(max_joltage(bank, 12) for bank in banks)


def max_joltage(bank: list[int], iterations: int) -> int:
    joltage = 0
    index = 0
    for remaining in reversed(range(iterations)):
        part = bank[index : len(bank) - remaining]
        value = max(part)
        index += part.index(value) + 1
        joltage = joltage * 10 + value
    return joltage


if __name__ == '__main__':
    DAY = 3

    assert part1(EXAMPLE) == 357
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 3121910778619
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
