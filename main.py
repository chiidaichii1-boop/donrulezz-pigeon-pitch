#!/usr/bin/env python3
"""Pigeon Pitch, One Line.

Writes one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt: the elevator
pitch a city pigeon gives investors for its startup.

The pitch: a pigeon-run rentals business for statue heads. It is a real
investor pitch (the ask, the economics, the view) with a punchline only a
pigeon could deliver -- the "deposit" every guest leaves behind.
"""

import os

# One line, English, well under the 200-character cap. The em dash is a
# single character; the line has no trailing newline in the output file.
PITCH = (
    "Invest in Statuebnb: my flock rents perches on the city's bronze "
    "heads \u2014 zero rent, skyline views, and every guest leaves a "
    "deposit on the mayor."
)


def output_path():
    """Return the path of the entry file, honouring the harness env var."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")

def main():
    """Write the pitch, exactly one line, with no trailing newline."""
    text = PITCH.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
