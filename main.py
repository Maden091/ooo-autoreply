"""Outputs a single-line out-of-office auto-reply for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = "Out of office until Monday; my boss has my number, just not this one."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{ENTRY}\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
