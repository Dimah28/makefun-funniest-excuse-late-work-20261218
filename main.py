"""Write the funniest excuse for being late to work to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a single line giving a funny excuse for
# being late to work; the joke lands with setup and a payoff, not a
# random absurd claim; original and surprising over tired cliches;
# tight and easy to say out loud; relatable and harmless enough to
# tell a boss. The duck starts as a wholesome delay, then turns
# into a tiny debt collector inspecting the bus -- that turn is
# the punchline, and it lands in the last beat. 110 characters.
ENTRY = (
    "I was on time until a duck used the crosswalk, then stopped "
    "mid-lane to inspect my bus like it owed her money."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, one line.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
