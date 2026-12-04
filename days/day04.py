"""Dzien 04 - https://adventofcode.com/2026/day/4

Uruchamianie (z katalogu repo): ./aoc.py run 4 -s   (sample)   |   ./aoc.py run 4   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md

Kazda linia inputu = jeden kod kreskowy (litery roygbv i '?'). Wynik = suma po kodach.
"""


def parse(text: str):
    return text.strip().splitlines()


def fits_pattern_length(barcode: str, pattern_length: int) -> bool:
    pattern_slots: list[str | None] = [None] * pattern_length

    for index, color in enumerate(barcode):
        if color == "?":
            continue

        slot = index % pattern_length
        if pattern_slots[slot] is None:
            pattern_slots[slot] = color
        elif pattern_slots[slot] != color:
            return False

    return True


def min_instructions(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        if fits_pattern_length(barcode, pattern_length):
            return pattern_length
    return len(barcode)


def part1(barcodes: list[str]) -> int | str:
    return sum(min_instructions(barcode) for barcode in barcodes)


def part2(barcodes: list[str]) -> int | str:
    giant_barcode = "".join(barcodes)
    return min_instructions(giant_barcode)
