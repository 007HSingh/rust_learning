#!/usr/bin/env python3
"""Check every Rustlings exercise and rewrite the progress block in README.md.

An exercise is ticked when it passes what Rustlings itself checks:
build, Clippy, tests (where enabled) and a successful run.
"""

import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CRATE = ROOT / "rustlings"
README = ROOT / "README.md"
START, END = "<!-- progress:start -->", "<!-- progress:end -->"

NO_TEST = {
    "intro1",
    "intro2",
    "variables1",
    "variables2",
    "variables3",
    "variables4",
    "variables5",
    "variables6",
    "functions1",
    "functions2",
    "functions3",
    "functions4",
    "functions5",
    "primitive_types1",
    "primitive_types2",
    "primitive_types3",
    "primitive_types5",
    "move_semantics5",
    "enums1",
    "enums2",
    "strings1",
    "strings2",
    "strings4",
    "modules1",
    "modules2",
    "modules3",
    "options3",
    "errors3",
    "errors5",
    "generics1",
    "lifetimes2",
    "lifetimes3",
    "arc1",
    "threads1",
    "threads2",
    "macros1",
    "macros2",
    "macros3",
    "macros4",
    "clippy1",
    "clippy2",
    "clippy3",
}
STRICT_CLIPPY = {"clippy1", "clippy2", "clippy3"}

BOOK = {
    "00_intro": "1",
    "01_variables": "3.1",
    "02_functions": "3.3",
    "03_if": "3.5",
    "04_primitive_types": "3.2, 4.3",
    "05_vecs": "8.1",
    "06_move_semantics": "4.1-4.2",
    "07_structs": "5",
    "08_enums": "6, 19",
    "09_strings": "8.2",
    "10_modules": "7",
    "11_hashmaps": "8.3",
    "12_options": "10.1",
    "13_error_handling": "9",
    "14_generics": "10",
    "15_traits": "10.2",
    "16_lifetimes": "10.3",
    "17_tests": "11",
    "18_iterators": "13.2-13.4",
    "19_smart_pointers": "15, 16.3",
    "20_threads": "16.1-16.3",
    "21_macros": "20.5",
    "22_clippy": "Appendix D",
    "23_conversions": "n/a",
    "quizzes": "mixed",
}


def cargo_ok(*args):
    try:
        result = subprocess.run(
            ["cargo", *args],
            cwd=CRATE,
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=180,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False
    return result.returncode == 0


def passes(name):
    bin_args = ["--quiet", "--bin", name]
    lint_args = ["--", "-D", "warnings"] if name in STRICT_CLIPPY else []
    return (
        cargo_ok("build", *bin_args)
        and cargo_ok("clippy", *bin_args, *lint_args)
        and (name in NO_TEST or cargo_ok("test", *bin_args))
        and cargo_ok("run", *bin_args)
    )


def bar(done, total, width):
    filled = done * width // total
    return "█" * filled + "░" * (width - filled)


def title(folder):
    return re.sub(r"^\d+_", "", folder).replace("_", " ").title()


def render(topics):
    done = sum(ok for items in topics.values() for _, _, ok in items)
    total = sum(len(items) for items in topics.values())
    percent = done * 100 // total
    out = [
        '<div align="center">',
        "",
        (
            f"![Solved](https://img.shields.io/badge/solved-{done}%2F{total}-a6e3a1"
            "?style=for-the-badge&labelColor=1e1e2e)"
        ),
        "",
        f"`{bar(done, total, 30)}` **{percent}%**",
        "",
        "</div>",
        "",
        "| | Topic | Book ch. | Progress | Solved |",
        "| :-: | --- | :-: | --- | :-: |",
    ]
    for folder, items in topics.items():
        d, t = sum(ok for _, _, ok in items), len(items)
        icon = "✅" if d == t else "🟡" if d else "⬜"
        out.append(
            f"| {icon} | {title(folder)} | {BOOK.get(folder, 'n/a')} "
            f"| `{bar(d, t, 10)}` | {d}/{t} |"
        )
    out += ["", "### Exercise checklist", ""]
    for folder, items in topics.items():
        d = sum(ok for _, _, ok in items)
        out += [
            "<details>",
            f"<summary><b>{title(folder)}</b> · {d}/{len(items)}</summary>",
            "",
        ]
        out += [
            f"- [{'x' if ok else ' '}] [`{name}`]({path})" for name, path, ok in items
        ]
        out += ["", "</details>", ""]
    return "\n".join(out).rstrip()


def main():
    manifest = tomllib.loads((CRATE / "Cargo.toml").read_text())
    exercises = [
        (b["name"], b["path"])
        for b in manifest["bin"]
        if b["path"].startswith("exercises/")
    ]
    if not cargo_ok("--version") or not cargo_ok("clippy", "--version"):
        sys.exit("cargo and clippy are required")

    results = {}
    for name, _ in exercises:
        results[name] = passes(name)
        print(f"{'PASS' if results[name] else 'todo'}  {name}", flush=True)

    results["intro1"] &= any(ok for n, ok in results.items() if n != "intro1")

    topics = {}
    for name, path in exercises:
        folder = Path(path).parent.name
        topics.setdefault(folder, []).append((name, f"rustlings/{path}", results[name]))

    text = README.read_text()
    if START not in text or END not in text:
        sys.exit("progress markers missing from README.md")
    head, rest = text.split(START, 1)
    tail = rest.split(END, 1)[1]
    README.write_text(f"{head}{START}\n{render(topics)}\n{END}{tail}")


if __name__ == "__main__":
    main()
