# Advent of Code 2026

Zadania: codziennie 1-12 XII o 6:00 czasu polskiego (polnoc EST).
Leaderboard Skydance: https://adventofcode.com/2026/leaderboard/private (kod 3239080-37614788).
Zasada konkursu: bez AI do rozwiazywania zadan.

## Start dnia
```bash
source .venv/bin/activate
./aoc.py new 1          # szablon days/day01.py + input (gdy AOC_SESSION w .env)
./aoc.py run 1 -s       # test na inputs/day01_sample.txt (wklej przyklad z tresci)
./aoc.py run 1          # pelny input
./aoc.py run 1 -s2      # drugi przyklad: inputs/day01_sample2.txt (analogicznie -s3, ...)
```

Ciasteczko sesji: skopiuj `.env.example` do `.env` i wpisz `AOC_SESSION` (adventofcode.com -> DevTools -> Cookies -> `session`).
Bez niego `aoc.py` tylko powie, gdzie wkleic input recznie.

## Jak to dziala

Plik `days/dayNN.py` sam nic nie uruchamia - to tylko trzy funkcje:

```python
def parse(text: str):          # surowy tekst inputu -> struktura (domyslnie lista linii)
def part1(data) -> int | str:  # dostaje wynik parse()
def part2(data) -> int | str:
```

Odpala je `./aoc.py run N`: wczytuje modul, czyta `inputs/dayNN.txt` (albo `_sample.txt` z `-s`),
przepuszcza przez `parse`, wola `part1` i `part2` i drukuje wynik z czasem:

```text
part1: 0   (0.0 ms)
part2: 0   (0.0 ms)
```

Dopoki nic nie napiszesz, obie czesci zwracaja 0. Logike piszesz w `part1`/`part2`; gdy dzien wymaga
innego wejscia (liczby, siatka, bloki rozdzielone pusta linia), zmieniasz `parse` i oba party dostaja
gotowa strukture.

Runner odmawia startu, gdy plik wejsciowy nie istnieje lub jest pusty
(`pusty lub brak pliku wejsciowego`). `./aoc.py new N` tworzy pusty `inputs/dayNN_sample.txt` - przyklad
z tresci trzeba wkleic recznie. Pelny input: `./aoc.py fetch N` (wymaga `AOC_SESSION`).

## Wersja C++ (rownolegla)

Ten sam dzien mozna rozwiazac tez w C++. Pliki leza w `cpp/`, runner jest wspolny - dochodzi flaga `--cpp`:

```bash
./aoc.py new 1 --cpp        # cpp/day01.cpp z szablonu (input jak w wersji Pythonowej)
./aoc.py run 1 -s --cpp     # kompiluje do build/day01 (tylko gdy zrodlo lub aoc.hpp nowsze) i odpala na sample
./aoc.py run 1 --cpp        # pelny input
```

Szablon `cpp/dayNN.cpp` ma te same trzy funkcje co Python i konczy sie makrem, ktore dostarcza `main()`:

```cpp
using Data = std::vector<std::string>;
static Data parse(const std::string& text) { return aoc::lines(text); }
static aoc::Result part1(const Data& data) { return 0; }   // Result = variant<long long, string>
static aoc::Result part2(const Data& data) { return 0; }
AOC_MAIN(parse, part1, part2)
```

Zmieniasz `Data` i `parse`, gdy dzien potrzebuje innej struktury niz lista linii. W `cpp/aoc.hpp` sa pomocnicze
`aoc::lines`, `aoc::blocks` (bloki po pustej linii), `aoc::split`, `aoc::strip`, `aoc::ints` (wszystkie liczby
z tekstu). Format wyjscia i pomiar czasu sa identyczne jak w Pythonie, wiec wyniki obu wersji mozna porownac
jeden pod drugim.

Kompilator: `c++` z PATH (Apple clang), flagi `-std=c++20 -O2 -Wall -Wextra`. Nadpisanie: zmienne srodowiskowe
`CXX` i `CXXFLAGS`, np. `CXXFLAGS="-std=c++20 -O0 -g" ./aoc.py run 1 --cpp` do debugowania w lldb.
Plik `.clangd` daje podpowiedzi w Cursorze/VS Code (rozszerzenie clangd). Binarki w `build/` sa w `.gitignore`.

## Debug

- `print()` w srodku `part1`/`part2` dziala normalnie, runner nie przechwytuje stdout.
- VS Code / Cursor: F5 -> "AoC: run day (sample)" lub "AoC: run day (input)" (`.vscode/launch.json`),
  pyta o numer dnia, breakpointy w `days/dayNN.py` dzialaja.
- Szybki REPL z katalogu repo:
  ```bash
  python -c "from days.day01 import *; print(part1(parse(open('inputs/day01_sample.txt').read())))"
  ```
