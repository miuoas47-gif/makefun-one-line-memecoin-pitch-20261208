#!/usr/bin/env python3
"""One-Line Memecoin Pitch: RentDue.

Writes the invented memecoin's name and its one-sentence pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output) and prints it.
Fully deterministic: no randomness, no clock, no network.
"""

import os

# The entry itself: an invented memecoin that does not exist.
COIN_NAME = "RentDue"
# Exactly one sentence, pitched with a completely straight face.
PITCH = (
    "RentDue is a yield-bearing digital asset backed by the one monthly "
    "payment every holder already makes on time, guaranteed to be due "
    "again on the first."
)
TEXT = COIN_NAME + "\n" + PITCH + "\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    # Grader reads /output as another user: world-readable, as required.
    os.chmod(path, 0o644)
    print(TEXT, end="")


if __name__ == "__main__":
    main()
