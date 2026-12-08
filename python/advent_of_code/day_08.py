import itertools
import math

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""


def distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def part1(input_data: str, number_connections: int = 1000) -> int:
    coordinates: list[tuple[int, int, int]] = [tuple(map(int, line.split(','))) for line in input_data.splitlines()]
    coordinate_to_circuit: dict[tuple[int, int, int], int] = {co: i for i, co in enumerate(coordinates)}
    circuit_to_coordinates: dict[int, set[tuple[int, int, int]]] = {i: {co} for i, co in enumerate(coordinates)}
    queue = sorted(itertools.combinations(coordinates, 2), key=lambda c: distance(c[0], c[1]), reverse=True)
    for _ in range(number_connections):
        co_a, co_b = queue.pop()
        circuit_a = coordinate_to_circuit[co_a]
        circuit_b = coordinate_to_circuit[co_b]
        if circuit_a != circuit_b:
            new_circuit = min(circuit_a, circuit_b)
            old_circuit = max(circuit_a, circuit_b)
            circuit_to_coordinates[new_circuit] |= circuit_to_coordinates[old_circuit]
            del circuit_to_coordinates[old_circuit]
            for co, circuit in coordinate_to_circuit.items():
                if circuit == old_circuit:
                    coordinate_to_circuit[co] = new_circuit
    circuit_sizes = sorted([len(coordinates) for coordinates in circuit_to_coordinates.values()], reverse=True)
    return circuit_sizes[0] * circuit_sizes[1] * circuit_sizes[2]


def part2(input_data: str) -> int:
    coordinates: list[tuple[int, int, int]] = [tuple(map(int, line.split(','))) for line in input_data.splitlines()]
    coordinate_to_circuit: dict[tuple[int, int, int], int] = {co: i for i, co in enumerate(coordinates)}
    circuit_to_coordinates: dict[int, set[tuple[int, int, int]]] = {i: {co} for i, co in enumerate(coordinates)}
    queue = sorted(itertools.combinations(coordinates, 2), key=lambda c: distance(c[0], c[1]), reverse=True)
    result = None
    while len(circuit_to_coordinates) > 1:
        co_a, co_b = queue.pop()
        circuit_a = coordinate_to_circuit[co_a]
        circuit_b = coordinate_to_circuit[co_b]
        if circuit_a != circuit_b:
            result = co_a[0] * co_b[0]
            new_circuit = min(circuit_a, circuit_b)
            old_circuit = max(circuit_a, circuit_b)
            circuit_to_coordinates[new_circuit] |= circuit_to_coordinates[old_circuit]
            del circuit_to_coordinates[old_circuit]
            for co, circuit in coordinate_to_circuit.items():
                if circuit == old_circuit:
                    coordinate_to_circuit[co] = new_circuit
    return result


if __name__ == '__main__':
    DAY = 8

    assert part1(EXAMPLE, number_connections=10) == 40
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 25272
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
