#!/usr/bin/env python3
"""Narzedzia AoC 2026.

./aoc.py new 3        # tworzy days/day03.py z szablonu + pobiera input (jesli jest AOC_SESSION)
./aoc.py fetch 3      # pobiera inputs/day03.txt
./aoc.py run 3        # uruchamia days/day03.py na inputs/day03.txt
./aoc.py run 3 -s     # uruchamia na inputs/day03_sample.txt
./aoc.py run 3 -s2    # uruchamia na inputs/day03_sample2.txt (kolejne przyklady: -s3, ...)

Wersja C++ (ta sama flaga do new i run):
./aoc.py new 3 --cpp  # tworzy cpp/day03.cpp z szablonu (+ input jak wyzej)
./aoc.py run 3 --cpp  # kompiluje cpp/day03.cpp do build/day03 (gdy zrodlo nowsze) i uruchamia
"""

import importlib.util
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent
DAYS = ROOT / "days"
INPUTS = ROOT / "inputs"
CPP = ROOT / "cpp"
BUILD = ROOT / "build"
CXX = os.environ.get("CXX", "c++")
CXXFLAGS = shlex.split(os.environ.get("CXXFLAGS", "-std=c++20 -O2 -Wall -Wextra"))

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

CPP_TEMPLATE = """// Dzien {day:02d} - https://adventofcode.com/{year}/day/{day}
//
// Uruchamianie (z katalogu repo): ./aoc.py run {day} -s --cpp   (sample)   |   ./aoc.py run {day} --cpp   (pelny input)
// Runner kompiluje do build/day{day:02d} i wola parse(text) -> part1(data), part2(data). Szczegoly: README.md

#include "aoc.hpp"

using Data = std::vector<std::string>;

static Data parse(const std::string& text) {{ return aoc::lines(text); }}

static aoc::Result part1(const Data& data) {{
    (void)data;
    return 0;
}}

static aoc::Result part2(const Data& data) {{
    (void)data;
    return 0;
}}

AOC_MAIN(parse, part1, part2)
"""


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


def new(day: int, cpp: bool = False):
    if cpp:
        f = CPP / f"day{day:02d}.cpp"
        template = CPP_TEMPLATE
    else:
        f = DAYS / f"day{day:02d}.py"
        template = TEMPLATE
    if f.exists():
        print(f"istnieje: {f}")
    else:
        f.write_text(template.format(day=day, year=YEAR))
        print(f"utworzono {f}")
    sample = INPUTS / f"day{day:02d}_sample.txt"
    sample.touch()
    fetch(day)


def input_path(day: int, sample: str | None) -> Path:
    """sample: None = pelny input, "" = dayNN_sample.txt, "2" = dayNN_sample2.txt itd."""
    name = f"day{day:02d}.txt" if sample is None else f"day{day:02d}_sample{sample}.txt"
    inp = INPUTS / name
    if not inp.exists() or inp.stat().st_size == 0:
        sys.exit(f"pusty lub brak pliku wejsciowego: {inp}")
    return inp


def build_cpp(day: int) -> Path:
    src = CPP / f"day{day:02d}.cpp"
    if not src.exists():
        sys.exit(f"brak zrodla: {src}  (./aoc.py new {day} --cpp)")
    BUILD.mkdir(exist_ok=True)
    exe = BUILD / f"day{day:02d}"
    stamp = BUILD / f"day{day:02d}.flags"  # zapamietane CXX+CXXFLAGS, zmiana flag = rekompilacja
    cmd = [CXX, *CXXFLAGS, "-I", str(CPP), "-o", str(exe), str(src)]
    deps = [src, CPP / "aoc.hpp"]
    stale = not exe.exists() or any(
        d.stat().st_mtime > exe.stat().st_mtime for d in deps if d.exists()
    )
    if stale or not stamp.exists() or stamp.read_text() != shlex.join(cmd):
        print("$", shlex.join(cmd), flush=True)
        subprocess.run(cmd, check=True)
        stamp.write_text(shlex.join(cmd))
    return exe


def sample_flag(flags: set[str]) -> str | None:
    """-s -> "", -s2 -> "2", brak -> None."""
    for f in flags:
        if f == "-s" or (f.startswith("-s") and f[2:].isdigit()):
            return f[2:]
    return None


def run_cpp(day: int, sample: str | None):
    inp = input_path(day, sample)
    exe = build_cpp(day)
    sys.exit(subprocess.run([str(exe), str(inp)], check=False).returncode)


def run(day: int, sample: str | None):
    f = DAYS / f"day{day:02d}.py"
    inp = input_path(day, sample)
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
    cmd, day, flags = argv[1], int(argv[2]), set(argv[3:])
    cpp = "--cpp" in flags
    if cmd == "new":
        new(day, cpp)
    elif cmd == "fetch":
        fetch(day)
    elif cpp:
        run_cpp(day, sample_flag(flags))
    else:
        run(day, sample_flag(flags))


if __name__ == "__main__":
    main(sys.argv)
