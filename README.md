# Funniest Excuse for Missing a Meeting

A minimal Python script that outputs a single-line excuse for missing a meeting.

## What it does

- Validates that the excuse text is a single non-empty line.
- Writes the line followed by a newline (`\n`) to `entry.txt` inside the directory set by `MAKEFUN_OUTPUT_DIR` (defaults to `/output`, creating the directory if needed).
- Prints the same line to stdout.

## Run

```bash
python3 main.py
```

Or specify a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/missing-meeting-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
