import itertools

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""


def parse_input(input_data: str) -> tuple[list[tuple[int, int]], list[int]]:
    ranges_str, ids_str = input_data.split('\n\n')
    ranges = [(int(line.split('-')[0]), int(line.split('-')[1])) for line in ranges_str.splitlines()]
    ids = [int(line) for line in ids_str.splitlines()]
    return ranges, ids


def part1(input_data: str) -> int:
    ranges, ids = parse_input(input_data)
    return sum([any(lower <= id_ <= upper for lower, upper in ranges) for id_ in ids])


def part2(input_data: str) -> int:
    ranges = set(parse_input(input_data)[0])
    while True:
        could_merge = False
        for range_1, range_2 in itertools.combinations(ranges, 2):
            if range_2[0] < range_1[0]:
                range_1, range_2 = range_2, range_1
            if new_range := merge_ranges(*range_1, *range_2):
                ranges.remove(range_1)
                ranges.remove(range_2)
                ranges.add(new_range)
                could_merge = True
                break
        if not could_merge:
            break
    return sum(upper - lower + 1 for lower, upper in ranges)


def merge_ranges(lower_1: int, upper_1: int, lower_2: int, upper_2: int) -> tuple[int, int] | None:
    assert lower_1 <= lower_2
    assert lower_1 <= upper_1
    assert lower_2 <= upper_2
    if upper_2 <= upper_1:
        # 2 fits inside 1
        return lower_1, upper_1
    if lower_2 <= upper_1 <= upper_2:
        # partial overlap
        return lower_1, upper_2
    return None


if __name__ == '__main__':
    DAY = 5

    assert part1(EXAMPLE) == 3
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 14
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
