from collections import defaultdict

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""


def rolls_which_can_be_removed(rolls: set[tuple[int, int]]) -> set[tuple[int, int]]:
    number_of_adjacent_rolls = defaultdict(int)
    for x, y in rolls:
        number_of_adjacent_rolls[(x - 1, y - 1)] += 1
        number_of_adjacent_rolls[(x - 1, y)] += 1
        number_of_adjacent_rolls[(x - 1, y + 1)] += 1
        number_of_adjacent_rolls[(x, y - 1)] += 1
        number_of_adjacent_rolls[(x, y + 1)] += 1
        number_of_adjacent_rolls[(x + 1, y - 1)] += 1
        number_of_adjacent_rolls[(x + 1, y)] += 1
        number_of_adjacent_rolls[(x + 1, y + 1)] += 1
    return {roll for roll in rolls if number_of_adjacent_rolls[roll] < 4}


def part1(input_data: str) -> int:
    rolls = {(x, y) for x, line in enumerate(input_data.splitlines()) for y, char in enumerate(line) if char == '@'}
    return len(rolls_which_can_be_removed(rolls))


def part2(input_data: str) -> int:
    rolls = {(x, y) for x, line in enumerate(input_data.splitlines()) for y, char in enumerate(line) if char == '@'}
    total_removed = 0
    while rolls_to_remove := rolls_which_can_be_removed(rolls):
        rolls -= rolls_to_remove
        total_removed += len(rolls_to_remove)
    return total_removed


if __name__ == '__main__':
    DAY = 4

    assert part1(EXAMPLE) == 13
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 43
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
