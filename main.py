"""One Line: The Funniest Excuse for Being Late.

The joke: blind trust in navigation. The GPS confidently announced
arrival, so the narrator celebrated a successful journey for twenty
minutes -- in entirely the wrong parking lot. The confidence of the
machine versus the reality of being lost is the whole gag.
"""

import os

ENTRY = (
    "Sorry I'm late: my GPS said 'you have arrived,' so I spent "
    "twenty minutes celebrating in the wrong parking lot."
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the one-line entry to /output/entry.txt and return it."""
    # Guard the format: exactly one non-empty line, short enough to
    # stay a punchy one-liner. Fails loudly instead of writing junk.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    assert 0 < len(ENTRY) <= 280, "entry length out of range"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
