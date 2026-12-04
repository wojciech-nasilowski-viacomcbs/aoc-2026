"""Dzien 03 - https://adventofcode.com/2026/day/3

Uruchamianie (z katalogu repo): ./aoc.py run 3 -s   (sample)   |   ./aoc.py run 3   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md
"""


def parse(text: str):
    return text.strip().splitlines()


def count_squares(data, axis_aligned_only: bool) -> int:
    trees = {
        (row, col)
        for row, line in enumerate(data)
        for col, char in enumerate(line)
        if char == "#"
    }
    for row_a, col_a in trees:
        for row_b, col_b in trees:
            delta_row = row_b - row_a
            delta_col = col_b - col_a

            if axis_aligned_only and delta_col != 0:
                continue

            if delta_row > 0 and delta_col >= 0:
                corner_c = (row_b + delta_col, col_b - delta_row)
                corner_d = (row_a + delta_col, col_a - delta_row)

                if corner_c in trees and corner_d in trees:
                    squares += 1

    return squares
def part1(data) -> int | str:
    return count_squares(data, axis_aligned_only=True)


def part2(data) -> int | str:
    return count_squares(data, axis_aligned_only=False)
