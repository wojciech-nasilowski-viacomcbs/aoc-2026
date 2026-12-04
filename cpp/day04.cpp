#include "aoc.hpp"

using Data = std::vector<std::string>;

static Data parse(const std::string& text) { return aoc::lines(text); }

static bool fits_pattern_length(const std::string& barcode, std::size_t pattern_length) {
    std::vector<char> pattern_slots(pattern_length, 0);
    for (std::size_t index = 0; index < barcode.size(); ++index) {
        const char color = barcode[index];
        if (color == '?') continue;
        char& slot = pattern_slots[index % pattern_length];
        if (slot == 0) slot = color;
        else if (slot != color) return false;
    }
    return true;
}

static long long min_instructions(const std::string& barcode) {
    for (std::size_t pattern_length = 1; pattern_length <= barcode.size(); ++pattern_length) {
        if (fits_pattern_length(barcode, pattern_length)) return pattern_length;
    }
    return barcode.size();
}

static aoc::Result part1(const Data& barcodes) {
    long long total = 0;
    for (const auto& barcode : barcodes) total += min_instructions(barcode);
    return total;
}

static aoc::Result part2(const Data& barcodes) {
    std::string giant_barcode;
    for (const auto& barcode : barcodes) giant_barcode += barcode;
    return min_instructions(giant_barcode);
}

AOC_MAIN(parse, part1, part2)
