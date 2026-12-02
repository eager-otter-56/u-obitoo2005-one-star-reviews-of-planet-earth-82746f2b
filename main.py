#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry writer.

Writes the one-line 1-star review of Planet Earth to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), creating the directory if needed
and setting the file mode to 0644.
"""

import os
import stat

TEXT = (
    "1 star. Checked in 44 years ago; 71% of the room is water and every "
    "tap runs salt, the heating dies nightly, and checkout is compulsory "
    "— date not disclosed."
)


def check_gate(text: str) -> None:
    """Kit gate: UTF-8 text of 1 to 159 characters, one line, not blank."""
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, gate is 1-159"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
