"""Write the one-line entry for the song-on-repeat contest.

The contest asks for a single line, 1-200 characters of UTF-8, naming
the song kept on repeat in headphones the longest plus the concrete
detail that makes it the entrant's own. This program validates that
shape before writing, so a bad edit fails loudly instead of shipping
an invalid entry.
"""

import os
import sys
from pathlib import Path

# Song first, then the replay detail: the season, the place, the exact
# moment that gets rewound, and the small cost of looping it.
LINE = (
    "'Fade Into You' by Mazzy Star — three winters of night buses, "
    "rewinding that first guitar slide, one earbud out for my stop, "
    "which I still missed twice."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line stripped, or raise if it breaks the format."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(cleaned)}"
        )
    if not cleaned:
        raise ValueError("entry must not be blank")
    return cleaned


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local runs."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def write_entry(line: str, destination: Path) -> None:
    """Write atomically: a half-written entry should never be graded."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    tmp = destination.with_suffix(".txt.tmp")
    tmp.write_text(line + "\n", encoding="utf-8")
    tmp.replace(destination)


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as err:
        print(f"invalid entry: {err}", file=sys.stderr)
        return 1
    destination = output_path()
    write_entry(line, destination)
    print(f"wrote {len(line)} characters to {destination}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
