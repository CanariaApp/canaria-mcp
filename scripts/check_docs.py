#!/usr/bin/env python3
"""Style checks for every public text file in this repository.

Usage:
    python3 scripts/check_docs.py

Fails (exit 1) on an em or en dash, or a code identifier (a module.Class name), in README.md,
the other top-level Markdown files, docs/, scripts/ and .github/. Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
#: Files that are never public text: a compiled cache or a desktop metadata file left on disk.
SKIP_NAMES = {"__pycache__", ".DS_Store"}
DASHES = {"\u2014": "em dash", "\u2013": "en dash"}
CODE_IDENTIFIER = re.compile(r"\b[a-z]+(_[a-z]+)+\.[A-Z][A-Za-z]+\b")


def files() -> list[Path]:
    out = [p for p in ROOT.glob("*.md")]
    for folder, pattern in (("docs", "*.md"), ("scripts", "**/*"), (".github", "**/*")):
        out += [p for p in (ROOT / folder).glob(pattern) if p.is_file() and not SKIP_NAMES & set(p.parts)]
    return sorted(set(out))


def main() -> int:
    problems = []
    for path in files():
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # A binary file has no prose to check.
        rel = path.relative_to(ROOT).as_posix()
        for number, line in enumerate(text.splitlines(), 1):
            problems += [f"{rel}:{number}: {name}" for char, name in DASHES.items() if char in line]
            problems += [f"{rel}:{number}: code identifier {m.group(0)!r}" for m in CODE_IDENTIFIER.finditer(line)]
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
