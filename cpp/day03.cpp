// Dzien 03 - https://adventofcode.com/2026/day/3
//
// Uruchamianie (z katalogu repo): ./aoc.py run 3 -s --cpp   (sample)   |   ./aoc.py run 3 --cpp   (pelny input)
// Runner kompiluje do build/day03 i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md

#include "aoc.hpp"

using Data = std::vector<std::string>;

static Data parse(const std::string& text) { return aoc::lines(text); }

static aoc::Result part1(const Data& data) {
    (void)data;
    return 0;
}

static aoc::Result part2(const Data& data) {
    (void)data;
    return 0;
}

AOC_MAIN(parse, part1, part2)
