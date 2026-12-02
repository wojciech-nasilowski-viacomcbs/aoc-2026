// Dzien 02 - https://adventofcode.com/2026/day/2
//
// Uruchamianie (z katalogu repo): ./aoc.py run 2 -s --cpp   (sample)   |   ./aoc.py run 2 --cpp   (pelny input)
// Runner kompiluje do build/day02 i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md

#include "aoc.hpp"

#include <map>

using Data = std::vector<std::string>;

static const std::string path = "roygbv";

static Data parse(const std::string& text) { return aoc::lines(text); }

static long long calculate(const std::string& program, const std::string& path = ::path) {
    std::size_t cmdIdx = 0;
    std::size_t pathIdx = 0;
    long long distance = 0;

    while (cmdIdx < program.size()) {
        pathIdx += 1;
        if (pathIdx >= path.size()) {
            pathIdx = 0;
        }
        distance += 1;
        if (program[cmdIdx] == path[pathIdx]) {
            cmdIdx += 1;
        }
    }
    return distance;
}

static aoc::Result part1(const Data& data) {
    const std::string& program = data[0];
    return calculate(program);
}

static aoc::Result part2(const Data& data) {
    const std::string& program = data[0];

    std::map<char, int> counts;
    for (char color : program) {
        counts[color] += 1;
    }

    std::string optimalOrder;
    optimalOrder += path[0];
    optimalOrder += std::string(path.rbegin(), path.rend() - 1);

    std::string rearranged;
    for (char color : optimalOrder) {
        while (counts[color] > 0) {
            rearranged += color;
            counts[color] -= 1;
        }
    }

    return calculate(rearranged);
}

AOC_MAIN(parse, part1, part2)
