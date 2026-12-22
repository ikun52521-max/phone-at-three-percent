"""Write the one-line entry to entry.txt.

The joke compresses a dying-phone panic into three urgent errands:
a compliment, relationship advice, and a farewell to the charger.
Keeping the line as named parts makes the 120-character budget
explicit and easy to check before writing.
"""

import os
from pathlib import Path

MAX_CHARS = 120

# Three beats, in priority order, as the battery dies.
BEATS = (
    "I'm at 3%, so quickly: yes, you look great, ",
    "no, don't text him back, ",
    "and tell my charger I forgive her for leaving me.",
)

LINE = "".join(BEATS)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_dir() -> Path:
    """Prefer the sandbox /output mount; fall back to ./output locally."""
    root = Path("/output")
    if root.is_dir() or os.access("/", os.W_OK):
        return root
    return Path("output")


def write_entry(line: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry(validate(LINE), output_dir())


if __name__ == "__main__":
    main()
