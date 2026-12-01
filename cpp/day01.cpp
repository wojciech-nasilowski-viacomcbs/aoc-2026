// Dzien 01 - https://adventofcode.com/2026/day/1
//
// Uruchamianie (z katalogu repo): ./aoc.py run 1 -s --cpp   (sample)   |   ./aoc.py run 1 --cpp   (pelny input)
// Runner kompiluje do build/day01 i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md

#include "aoc.hpp"
#include <map>
#include <unordered_map>

using Data = std::vector<std::string>;

static Data parse(const std::string& text) {
    return aoc::lines(text); 
}

static aoc::Result part1(const Data& data) {
    std::unordered_map<int, int> memo;
    for (const auto& line : data) {
        if (!line.empty()) ++memo[std::stoi(line)];
    }
    
    std::vector<std::pair<int, int>> v(memo.begin(), memo.end());
    auto result = 1;
    std::sort(v.begin(), v.end(),
          [](const auto& a, const auto& b) { return a.second < b.second; });

    for (int i = v.size() - 3; i < v.size(); i++)
        result *= v[i].first;
    return result;
}

static aoc::Result part2(const Data& data) {
    std::unordered_map<int, int> memo;
    for (const auto& line : data) {
        if (!line.empty()) ++memo[std::stoi(line)];
    }
    
    std::vector<std::pair<int, int>> v(memo.begin(), memo.end());
    auto result = 1;
    std::sort(v.begin(), v.end(),
          [](const auto& a, const auto& b) { return a.second < b.second; });

    for (int i = 0; i < 3; i++)
        result *= v[i].first;
    return result;
}

AOC_MAIN(parse, part1, part2)
