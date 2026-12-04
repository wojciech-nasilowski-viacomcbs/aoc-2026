// Dzien 04 - https://adventofcode.com/2026/day/4
//
// Uruchamianie (z katalogu repo): ./aoc.py run 4 -s --cpp   (sample)   |   ./aoc.py run 4 --cpp   (pelny input)
// Runner kompiluje do build/day04 i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md
//
// Kazda linia inputu = jeden kod kreskowy (litery roygbv i '?'). Wynik = suma po kodach.
// Struktura 1:1 z days/day04.py: fits(), min_instructions(), part1 = suma.

#include "aoc.hpp"

using Data = std::vector<std::string>;

static Data parse(const std::string& text) { return aoc::lines(text); }

// Czy wzorek o dlugosci p, powtarzany w kolko, moze pasowac do kodu ('?' pasuje do wszystkiego).
static bool fits(const std::string& code, std::size_t p) {
    // TODO: pozycje i, i+p, i+2p, ... musza miec ten sam kolor (pomijajac '?')
    (void)code;
    (void)p;
    return false;
}

// Najkrotszy wzorek pasujacy do kodu. p = code.size() pasuje zawsze.
static long long min_instructions(const std::string& code) {
    for (std::size_t p = 1; p <= code.size(); ++p) {
        if (fits(code, p)) return static_cast<long long>(p);
    }
    return static_cast<long long>(code.size());
}

static aoc::Result part1(const Data& data) {
    long long total = 0;
    for (const auto& code : data) total += min_instructions(code);
    return total;
}

static aoc::Result part2(const Data& data) {
    // Czesc 2: to byl jeden kod, znaki nowej linii sa przypadkowe -> sklej wszystkie linie
    std::string giant;
    for (const auto& code : data) giant += code;
    // TODO: ten sam problem co w czesci 1, ale dla jednego napisu o dlugosci 20000
    return min_instructions(giant);
}

AOC_MAIN(parse, part1, part2)
