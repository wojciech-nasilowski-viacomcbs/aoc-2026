#!/usr/bin/env python3
"""Narzedzia AoC 2026.

  ./aoc.py new 3        # tworzy days/day03.py z szablonu + pobiera input (jesli jest AOC_SESSION)
  ./aoc.py fetch 3      # pobiera inputs/day03.txt
  ./aoc.py run 3        # uruchamia days/day03.py na inputs/day03.txt
  ./aoc.py run 3 -s     # uruchamia na inputs/day03_sample.txt
"""
import importlib.util
import os
import sys
import time
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent
DAYS = ROOT / "days"
INPUTS = ROOT / "inputs"

TEMPLATE = '''"""Dzien {day:02d} - https://adventofcode.com/{year}/day/{day}

Uruchamianie (z katalogu repo): ./aoc.py run {day} -s   (sample)   |   ./aoc.py run {day}   (pelny input)
Runner wola parse(text) -> part1(data), part2(data) i drukuje wyniki. Szczegoly: README.md
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(data) -> int | str:
    return 0


def part2(data) -> int | str:
    return 0
'''


def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def fetch(day: int) -> Path:
    load_env()
    out = INPUTS / f"day{day:02d}.txt"
    if out.exists() and out.stat().st_size > 0:
        print(f"input juz jest: {out}")
        return out
    session = os.environ.get("AOC_SESSION")
    if not session:
        print("brak AOC_SESSION w .env - pobierz input recznie do", out)
        return out
    import requests

    r = requests.get(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        cookies={"session": session},
        headers={"User-Agent": "aoc-2026 local runner"},
        timeout=30,
    )
    r.raise_for_status()
    out.write_text(r.text)
    print(f"zapisano {out} ({len(r.text.splitlines())} linii)")
    return out


def new(day: int):
    f = DAYS / f"day{day:02d}.py"
    if f.exists():
        print(f"istnieje: {f}")
    else:
        f.write_text(TEMPLATE.format(day=day, year=YEAR))
        print(f"utworzono {f}")
    sample = INPUTS / f"day{day:02d}_sample.txt"
    sample.touch()
    fetch(day)


def run(day: int, sample: bool):
    f = DAYS / f"day{day:02d}.py"
    inp = INPUTS / (f"day{day:02d}_sample.txt" if sample else f"day{day:02d}.txt")
    if not inp.exists() or inp.stat().st_size == 0:
        sys.exit(f"pusty lub brak pliku wejsciowego: {inp}")
    spec = importlib.util.spec_from_file_location(f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    text = inp.read_text()
    for name in ("part1", "part2"):
        fn = getattr(mod, name, None)
        if fn is None:
            continue
        t = time.perf_counter()
        result = fn(mod.parse(text))
        print(f"{name}: {result}   ({(time.perf_counter() - t) * 1000:.1f} ms)")


def main(argv):
    if len(argv) < 3 or argv[1] not in {"new", "fetch", "run"}:
        sys.exit(__doc__)
    cmd, day = argv[1], int(argv[2])
    if cmd == "new":
        new(day)
    elif cmd == "fetch":
        fetch(day)
    else:
        run(day, "-s" in argv[3:])


if __name__ == "__main__":
    main(sys.argv)
