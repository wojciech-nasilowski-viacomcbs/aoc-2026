"""Dzien 01 - https://adventofcode.com/2026/day/1

Uruchamianie (z katalogu repo): ./aoc.py run 1 -s   (sample)   |   ./aoc.py run 1   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md
"""
from collections import defaultdict

def parse(text: str):
    return text.strip().splitlines()

def count_sorted(data):
    memo = defaultdict(int)
    for line in data:
        memo[int(line)] += 1
    return sorted(((n, k) for k, n in memo.items()))


def part1(data) -> int | str:
    memoSorted = count_sorted(data)
    top3 = memoSorted[-3:]
    print(top3)
    result = 1
    for item in top3:
        result *= item[1]
    return result

def part2(data) -> int | str:
    memoSorted = count_sorted(data)
    top3 = memoSorted[:3]
    print(top3)
    result = 1
    for item in top3:
        result *= item[1]
    return result
