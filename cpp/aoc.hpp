// Wspolny kod dla rozwiazan w C++: wczytanie inputu, pomocnicze parsowanie, main() z pomiarem czasu.
// Dzien NN: cpp/dayNN.cpp definiuje parse/part1/part2 i konczy sie AOC_MAIN(parse, part1, part2).
#pragma once

#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <variant>
#include <vector>

namespace aoc {
// Odpowiedz czesci: liczba albo tekst (jak `int | str` w wersji Pythonowej).
using Result = std::variant<long long, std::string>;
}  // namespace aoc

// W globalnym namespace i przed reszta naglowka: ADL nie zaglada do aoc:: dla std::variant,
// a szablony ponizej musza widziec ten operator w miejscu definicji.
inline std::ostream& operator<<(std::ostream& os, const aoc::Result& r) {
    std::visit([&](const auto& v) { os << v; }, r);
    return os;
}

namespace aoc {

inline std::string read_file(const std::string& path) {
    std::ifstream in(path, std::ios::binary);
    if (!in) {
        std::cerr << "nie moge otworzyc: " << path << '\n';
        std::exit(2);
    }
    std::ostringstream ss;
    ss << in.rdbuf();
    return ss.str();
}

// Usuwa biale znaki z poczatku i konca (odpowiednik text.strip()).
inline std::string strip(const std::string& s) {
    const char* ws = " \t\r\n";
    auto b = s.find_first_not_of(ws);
    if (b == std::string::npos) return "";
    auto e = s.find_last_not_of(ws);
    return s.substr(b, e - b + 1);
}

// Dzieli po separatorze; puste fragmenty zostaja (jak str.split(sep)).
inline std::vector<std::string> split(const std::string& s, char sep) {
    std::vector<std::string> out;
    std::string cur;
    for (char c : s) {
        if (c == sep) {
            out.push_back(cur);
            cur.clear();
        } else {
            cur += c;
        }
    }
    out.push_back(cur);
    return out;
}

// Linie tekstu po strip() (odpowiednik text.strip().splitlines()).
inline std::vector<std::string> lines(const std::string& text) {
    auto out = split(strip(text), '\n');
    for (auto& l : out)
        if (!l.empty() && l.back() == '\r') l.pop_back();
    return out;
}

// Bloki rozdzielone pusta linia (odpowiednik text.strip().split("\n\n")).
inline std::vector<std::string> blocks(const std::string& text) {
    std::vector<std::string> out;
    std::string cur;
    for (const auto& l : lines(text)) {
        if (l.empty()) {
            out.push_back(cur);
            cur.clear();
        } else {
            if (!cur.empty()) cur += '\n';
            cur += l;
        }
    }
    out.push_back(cur);
    return out;
}

// Wszystkie liczby calkowite w tekscie (ze znakiem), w kolejnosci wystapienia.
inline std::vector<long long> ints(const std::string& s) {
    std::vector<long long> out;
    for (size_t i = 0; i < s.size();) {
        bool neg = s[i] == '-' && i + 1 < s.size() && std::isdigit(static_cast<unsigned char>(s[i + 1]));
        if (neg || std::isdigit(static_cast<unsigned char>(s[i]))) {
            size_t j = i + (neg ? 1 : 0);
            long long v = 0;
            while (j < s.size() && std::isdigit(static_cast<unsigned char>(s[j]))) v = v * 10 + (s[j++] - '0');
            out.push_back(neg ? -v : v);
            i = j;
        } else {
            ++i;
        }
    }
    return out;
}

template <class Parse, class Part>
void run_part(const char* name, const std::string& text, Parse parse, Part part) {
    auto t0 = std::chrono::steady_clock::now();
    Result r = part(parse(text));
    auto ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
    std::cout << name << ": " << r << "   (" << std::fixed;
    std::cout.precision(1);
    std::cout << ms << " ms)\n";
}

template <class Parse, class P1, class P2>
int run(int argc, char** argv, Parse parse, P1 part1, P2 part2) {
    if (argc < 2) {
        std::cerr << "uzycie: " << argv[0] << " plik_wejsciowy\n";
        return 2;
    }
    const std::string text = read_file(argv[1]);
    run_part("part1", text, parse, part1);
    run_part("part2", text, parse, part2);
    return 0;
}

}  // namespace aoc

#define AOC_MAIN(parse, part1, part2) \
    int main(int argc, char** argv) { return aoc::run(argc, argv, parse, part1, part2); }
