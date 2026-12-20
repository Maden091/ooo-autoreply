import os
from pathlib import Path

MAX_CHARS = 200
ENTRY_TEXT = (
    "Out of office; I left my laptop open to keep Slack aggressively green."
)


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def validate_entry(text: str) -> str:
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single non-empty line.")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters ({len(cleaned)}).")
    return cleaned


def main() -> None:
    entry = validate_entry(ENTRY_TEXT)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
