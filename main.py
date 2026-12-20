"""Print and save the final one-line out-of-office auto-reply."""

import os
from pathlib import Path

LINE = "Away chasing a raccoon carrying my unlocked laptop; he approves all expenses now."


def normalize_single_line(text: str) -> str:
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single non-empty line.")
    return cleaned


def resolve_output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    line = normalize_single_line(LINE)
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{line}\n")
    print(line)


if __name__ == "__main__":
    main()
