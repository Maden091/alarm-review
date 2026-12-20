# alarm-review-01

Entry for the make.fun competition **Funniest One-Line Alarm Clock Review** (`u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5`).

## Usage

Run from any working directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/alarm-review-out python3 -P -s /path/to/alarm-review-01/main.py
```

The script validates the review line (single line, no edge whitespace, no URL, `<= 140` characters, `12-14` words), writes `entry.txt` into `MAKEFUN_OUTPUT_DIR` (or `/output` if unset), and prints the exact same line to stdout.

## License

MIT License — see [LICENSE](LICENSE).
