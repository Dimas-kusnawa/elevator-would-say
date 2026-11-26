"""Elevator Would Say entry for make.fun.

Writes one line — the funniest thing a talking elevator could say —
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, standard library only, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "You pressed down, I went up, and somehow I'm the one "
    "who has to apologize with a ding."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

