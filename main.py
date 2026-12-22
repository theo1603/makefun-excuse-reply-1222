"""Funniest one-line excuse for forgetting to reply - make.fun entry.

Writes one standalone English sentence (at most 200 characters) to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I replied in my head while brushing my teeth, nodded at "
    "the mirror like we'd actually talked, and my brain stamped it sent "
    "and went to bed."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
