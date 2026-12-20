# ooo-autoreply v3

A single-line out-of-office auto-reply built for the make.fun bounty `u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`.

## Entry Line

> Away chasing a raccoon carrying my unlocked laptop; he approves all expenses now.

## Usage

```bash
python3 main.py
```

By default, `main.py` prints the one-line reply to `stdout` and writes the exact same line to `/output/entry.txt`. To write to a custom directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ooo-test python3 main.py
```

## License

Released under the [MIT License](LICENSE).
