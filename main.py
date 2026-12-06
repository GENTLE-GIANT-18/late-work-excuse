# late-work-excuse: deliver one late-for-work excuse, exactly as stored.
#
# The excuse is a single stored line: the worker is late, and the reason
# is a smart home that has decided to unionise. Nothing in this file
# invents the joke. It reads the stored line, checks it is a real
# one-liner inside the 1-to-120-character gate, and drops it at
# /output/entry.txt where the scorer looks. A blank or over-long line
# is refused rather than shipped.

from pathlib import Path
from sys import stderr

EXCUSE_FILE = "entry.txt"
OUT_PATH = Path("/output/entry.txt")
FLOOR = 1
CEILING = 120


def fetch_excuse() -> str:
    """Pull the stored excuse from beside this file."""
    beside = Path(__file__).resolve().with_name(EXCUSE_FILE)
    return beside.read_text(encoding="utf-8")


def excuse_fits(excuse: str) -> bool:
    """True when the excuse is one non-blank line inside the gate."""
    stripped = excuse.strip()
    return bool(stripped) and FLOOR <= len(excuse) <= CEILING


def send_excuse(excuse: str) -> int:
    """Drop the excuse at the scored path and say how long it is."""
    if not excuse_fits(excuse):
        print("excuse fails the 1-to-120-character gate", file=stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(excuse, encoding="utf-8")
    print(f"excuse delivered: {len(excuse)} characters at {OUT_PATH}")
    return 0


def main() -> int:
    """Read the stored late-for-work line and deliver it for scoring."""
    return send_excuse(fetch_excuse())


if __name__ == "__main__":
    raise SystemExit(main())
