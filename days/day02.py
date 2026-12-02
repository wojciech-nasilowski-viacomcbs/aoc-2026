"""Dzien 02 - https://adventofcode.com/2026/day/2

Uruchamianie (z katalogu repo): ./aoc.py run 2 -s   (sample)   |   ./aoc.py run 2   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md
"""
from collections import defaultdict


path = "roygbv"


def parse(text: str):
    return text.strip().splitlines()


def calculate(program, path=path):
    cmdIdx = 0
    pathIdx = 0
    distance = 0

    while cmdIdx < len(program):
        pathIdx += 1
        if pathIdx >= len(path):
            pathIdx = 0
        distance += 1
        if program[cmdIdx] == path[pathIdx]:
            cmdIdx += 1

    return distance


def part1(data) -> int | str:
    program = data[0]
    return calculate(program)


def part2(data) -> int | str:
    program = data[0]
    counts = defaultdict(int)

    for color in program:
        counts[color] += 1

    distance = 0
    optimalOrder = path[0] + path[1:][::-1]
    program = ""
    for color in optimalOrder:
        while counts[color] > 0:
            program += color
            counts[color] -= 1

    return calculate(program)