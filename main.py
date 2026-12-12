"""Funniest error message for real life: adulting, laundry edition."""

import os
from pathlib import Path

ENTRY = (
    "ERROR 0x2BAD: Adulting process failed because the laundry has been "
    "sitting in the washing machine so long that it now legally "
    "qualifies as my dependent."
)
MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
