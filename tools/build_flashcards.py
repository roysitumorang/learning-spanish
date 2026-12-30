#!/usr/bin/env python3
"""Build flashcards/spanish.csv from lesson tables headed: Spanish | English | Note."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = ["Spanish", "English", "Note"]


def cells(line):
    return [re.sub(r"\*+", "", c).strip() for c in line.strip().strip("|").split("|")]


def main():
    cards, seen = [], set()
    for path in sorted((ROOT / "lessons").glob("*.md")):
        in_table = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                in_table = False
                continue
            row = cells(line)
            if row == HEADER:
                in_table = True
            elif in_table and not set(line) <= set("|-: "):
                if len(row) != 3 or not row[0] or not row[1]:
                    raise SystemExit(f"{path.name}: bad row: {line}")
                if row[0] in seen:
                    raise SystemExit(f"{path.name}: duplicate card: {row[0]}")
                seen.add(row[0])
                cards.append([*row, f"lesson-{path.stem}"])
    out = ROOT / "flashcards" / "spanish.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        f.write("#separator:Comma\n#html:false\n#columns:Spanish,English,Note,Tags\n#tags column:4\n")
        csv.writer(f, lineterminator="\n").writerows(cards)
    print(f"{len(cards)} cards -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
