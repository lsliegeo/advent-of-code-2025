from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."""


def part1(input_data: str) -> int:
    total_split = 0
    current_positions = {i for i, c in enumerate(input_data) if c == 'S'}
    splitters_by_row = [[i for i, c in enumerate(line) if c == '^'] for line in input_data.splitlines()]
    for splitters in splitters_by_row[1:]:
        new_positions = set()
        for position in current_positions:
            if position in splitters:
                total_split += 1
                new_positions.add(position - 1)
                new_positions.add(position + 1)
            else:
                new_positions.add(position)
        current_positions = new_positions
    return total_split


def part2(input_data: str) -> int:
    start_index = [i for i, c in enumerate(input_data) if c == 'S'][0]
    splitters_by_row = [[i for i, c in enumerate(line) if c == '^'] for line in input_data.splitlines()]
    cache = {}
    return branch_and_bound(0, start_index, splitters_by_row, cache)


def branch_and_bound(row: int, column: int, splitters_by_row: list, cache: dict[tuple[int, int], int]) -> int:
    if (row, column) not in cache:
        if row >= len(splitters_by_row):
            result = 1
        elif column in splitters_by_row[row]:
            result = branch_and_bound(row + 1, column - 1, splitters_by_row, cache) + branch_and_bound(row + 1, column + 1, splitters_by_row, cache)
        else:
            result = branch_and_bound(row + 1, column, splitters_by_row, cache)
        cache[(row, column)] = result
    return cache[(row, column)]


if __name__ == '__main__':
    DAY = 7

    assert part1(EXAMPLE) == 21
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 40
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
