"""Left on Read entry: write one excuse sentence to the output file."""

import os
from pathlib import Path

SENTENCE = (
    "Sorry, I read it holding a tray of 14 dumplings, typed the perfect reply "
    "with my chin into my notes app, and my notes app still hasn't replied either."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
