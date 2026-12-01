from __future__ import annotations

from typing import Literal

from pydantic import BaseModel
from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""


class Rotation(BaseModel):
    direction: Literal['L', 'R']
    amount: int

    @classmethod
    def from_str(cls, s: str) -> Rotation:
        return Rotation(
            direction=s[0],
            amount=int(s[1:]),
        )


def part1(input_data: str) -> int:
    rotations = list(map(Rotation.from_str, input_data.splitlines()))
    value = 50
    times_zero = 0
    for rotation in rotations:
        if rotation.direction == 'L':
            value -= rotation.amount
        else:
            value += rotation.amount
        value %= 100
        if value == 0:
            times_zero += 1
    return times_zero


def part2(input_data: str) -> int:
    rotations = list(map(Rotation.from_str, input_data.splitlines()))
    value = 50
    times_zero = 0
    for rotation in rotations:
        times_zero += rotation.amount // 100
        rotation.amount %= 100
        if rotation.direction == 'L':
            if value and rotation.amount >= value:
                times_zero += 1
            value -= rotation.amount
        else:
            if value and value + rotation.amount >= 100:
                times_zero += 1
            value += rotation.amount
        value %= 100
    return times_zero


if __name__ == '__main__':
    DAY = 1

    assert part1(EXAMPLE) == 3
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 6
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
