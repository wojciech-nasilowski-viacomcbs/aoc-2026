"""Dzien 03 - https://adventofcode.com/2026/day/3

Uruchamianie (z katalogu repo): ./aoc.py run 3 -s   (sample)   |   ./aoc.py run 3   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(data) -> int | str:
    count = 0
    for r, line in enumerate(data):
        idx = [c for c, ch in enumerate(line) if ch == "#"]
        pairs = [
            (idx[i], idx[j])
            for i in range(len(idx))
            for j in range(i + 1, len(idx))
        ]
        for c1, c2 in pairs:
            d = c2 - c1
            if r + d < len(data) and data[r + d][c1] == "#" and data[r + d][c2] == "#":
                count += 1
    return count


def part2(data) -> int | str:
    trees = {
        (row, col)
        for row, line in enumerate(data)
        for col, char in enumerate(line)
        if char == "#"
    }

    squares = 0
    for row_a, col_a in trees:
        for row_b, col_b in trees:
            delta_row = row_b - row_a
            delta_col = col_b - col_a

            if delta_row > 0 and delta_col >= 0:
                corner_c = (row_b + delta_col, col_b - delta_row)
                corner_d = (row_a + delta_col, col_a - delta_row)

                if corner_c in trees and corner_d in trees:
                    squares += 1

    return squares
