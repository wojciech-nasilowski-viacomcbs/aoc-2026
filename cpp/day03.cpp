// Dzien 03 - https://adventofcode.com/2026/day/3
//
// Uruchamianie (z katalogu repo): ./aoc.py run 3 -s --cpp   (sample)   |   ./aoc.py run 3 --cpp   (pelny input)
// Runner kompiluje do build/day03 i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md
//
// Struktura 1:1 z days/day03.py. Siatka: data[r][c] to znak w wierszu r, kolumnie c ('#' = drzewo).
// part1: kwadraty wyrownane do siatki (sample -> 5, pelne 5x5 '#' -> 30)
// part2: kwadraty pod dowolnym katem (sample2 -> 6, pelne 7x7 '#' -> 196)

#include "aoc.hpp"

#include <set>
#include <utility>

using Data = std::vector<std::string>;

static Data parse(const std::string& text) { return aoc::lines(text); }

static int count_squares(const Data& data, bool axis_aligned_only) {
    using Pos = std::pair<int, int>;
    std::set<Pos> trees;
    for (int row = 0; row < static_cast<int>(data.size()); ++row) {
        for (int col = 0; col < static_cast<int>(data[row].size()); ++col) {
            if (data[row][col] == '#') trees.insert({row, col});
        }
    }

    long long squares = 0;
    for (const auto& [row_a, col_a] : trees) {
        for (const auto& [row_b, col_b] : trees) {
            const int delta_row = row_b - row_a;
            const int delta_col = col_b - col_a;
            if (axis_aligned_only && delta_col != 0) continue;
            if (delta_row > 0 && delta_col >= 0) {
                Pos corner_c = {row_b + delta_col, col_b - delta_row};
                Pos corner_d = {row_a + delta_col, col_a - delta_row};
                if (trees.count(corner_c) == 1 && trees.count(corner_d) == 1) {
                    squares += 1;
                }
            }
        }
    }
    return squares;
}

static aoc::Result part1(const Data& data) {
    return count_squares(data, true);
}

static aoc::Result part2(const Data& data) {
    return count_squares(data, false);
}

AOC_MAIN(parse, part1, part2)
