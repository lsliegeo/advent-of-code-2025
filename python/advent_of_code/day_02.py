from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124"""


def id_is_valid_part_1(number: int) -> bool:
    number_str = str(number)
    if len(number_str) % 2:
        # Odd length
        return True
    l = len(number_str) // 2
    return number_str[:l] != number_str[-l:]


def part1(input_data: str) -> int:
    invalid_ids = []
    id_ranges = [(int(part.split('-')[0]), int(part.split('-')[1])) for part in input_data.split(',')]
    for id_range in id_ranges:
        for id_number in range(id_range[0], id_range[1] + 1):
            if not id_is_valid_part_1(id_number):
                invalid_ids.append(id_number)
    return sum(invalid_ids)


def id_is_valid_part_2(number: str) -> bool:
    max_length = len(number) // 2
    for l in range(1, max_length + 1):
        parts = len(number) // l
        if number[:l] * parts == number:
            return False
    return True


def part2(input_data: str) -> int:
    invalid_ids = []
    id_ranges = [(int(part.split('-')[0]), int(part.split('-')[1])) for part in input_data.split(',')]
    for id_range in id_ranges:
        for id_number in range(id_range[0], id_range[1] + 1):
            if not id_is_valid_part_2(str(id_number)):
                invalid_ids.append(id_number)
    return sum(invalid_ids)


if __name__ == '__main__':
    DAY = 2

    assert part1(EXAMPLE) == 1227775554
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 4174379265
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
