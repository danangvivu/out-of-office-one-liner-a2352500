#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line is a fixed, authored text: a person handing their laptop,
inbox and $40 for coffee to Priya before catching a train, and Priya
spending the $40 before the train even leaves.
"""

import os

# The line is composed from three beats so each beat can be checked
# on its own: the absence, the handover, and the punchline.
ABSENCE = "Out until Monday \u2014 "
HANDOVER = "I handed Priya my laptop, my inbox and $40 for coffee; "
PUNCHLINE = "she spent it before my train left."

ENTRY = ABSENCE + HANDOVER + PUNCHLINE


def main() -> None:
    # Guard: the composed line must stay exactly the authored 108 chars.
    if len(ENTRY) != 108 or not ENTRY.endswith("."):
        raise ValueError(f"entry changed unexpectedly: {ENTRY!r}")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
