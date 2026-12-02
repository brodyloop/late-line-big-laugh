#!/usr/bin/env python3
"""Late Line, Big Laugh — entry 1.

Writes one short line: the funniest excuse for being late to work.
Standard library only.
"""

import os

ENTRY = "The elevator stopped between floors and made me listen to its hold music twice before letting me out."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: one line, 1-140 chars, byte-exact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 140, "entry must be 1-140 chars"
    assert "\n" not in written, "entry must be a single line"
    print("entry.txt OK: %d chars" % len(written))


if __name__ == "__main__":
    main()
