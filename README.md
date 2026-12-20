# Out-of-Office Auto-Reply (v2)

Entry for the make.fun bounty: **The Funniest One-Line Out-of-Office Auto-Reply**.

## Usage

```bash
python3 main.py
```

By default, the script writes the single-line auto-reply to `/output/entry.txt` and prints the same line to stdout. Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` to a custom directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ooo-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
