[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/Maden091/missing-meeting/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/Maden091/missing-meeting/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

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
