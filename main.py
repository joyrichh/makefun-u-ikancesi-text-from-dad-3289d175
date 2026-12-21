#!/usr/bin/env python3
"""Text From Dad — writes one dad text reply to entry.txt.

Deterministic, pure stdlib, no network. Output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
from pathlib import Path

# The entry: battery melodrama escalating into a garage inheritance secret,
# punch saved for the final specific detail (the year). 114 characters, one
# line, blunt texting shorthand up front for authenticity. Chosen from ten
# scored candidates; stock dad-text cliches deliberately avoided.
TEXT = (
    "Phone at 4%. If I don't make it, the good drill is behind the "
    "paint cans your mother told me to throw out in 2019."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"gate: {len(TEXT)} chars, must be 1-160"
    assert TEXT.strip(), "gate: text must not be only whitespace"
    assert "\n" not in TEXT, "gate: one line only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
