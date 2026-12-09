#!/usr/bin/env python3
"""Write the one-line entry for Four Words, One Room.

The whole entry (one sentence of context plus the quoted line)
must fit in 140 characters, so the text is kept short on purpose:
the room is the final interview, and the regret is in the answer.
"""

import os

ENTRY = (
    "Final interview, four managers around the table, "
    "asked why I'd left my last job: "
    '"Honestly? They found out."'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    # Read it back: what the judge sees must be exactly this one line,
    # quoted as speech, with nothing else in the file.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"
    assert ENTRY.count('"') == 2 and ENTRY.endswith('"'), "line must be quoted"
    assert "\n" not in ENTRY, "entry must be a single line"

    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
