#!/usr/bin/env python3
"""The Moon files its four-billion-year review of Earth."""

import sys
from pathlib import Path

# A reviewer's ledger: service rendered, evidence noticed, verdict.
LEDGER = {
    "service": "I pulled your tides for four billion years",
    "evidence": "you lit your nights, stared back once, left footprints on my face",
    "verdict": "then stopped calling. ★★★☆☆",
}


def compose() -> str:
    line = f"{LEDGER['service']}; {LEDGER['evidence']}, {LEDGER['verdict']}"
    # Gate self-checks: one non-blank line, at most 140 characters.
    assert line.strip(), "review must not be blank"
    assert "\n" not in line and "\r" not in line, "review must be one line"
    assert len(line) <= 140, f"review is {len(line)} characters, over the gate"
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(compose() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
