"""make.fun entry: One Line: The Funniest Excuse for Being Late.

Writes exactly one line to the output file: a GPS excuse in which
blind trust in "you have arrived" leads to celebrating in the
wrong parking lot. The joke lands on misplaced confidence — the
speaker did not just get lost, they proudly celebrated arriving
in the wrong place.

The output path comes from the OUTPUT_PATH environment variable
when it is set and non-blank; otherwise it defaults to
/output/entry.txt, as required by the competition.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my GPS said 'you have arrived,' so I spent "
    "twenty minutes celebrating in the wrong parking lot."
)

assert len(LINE) == 111, f"Line must be exactly 111 characters, got {len(LINE)}"
assert len(LINE) < 200, "Line must stay under 200 characters"


def main() -> None:
    """Write the entry line plus a trailing newline to the output path."""
    output_path = os.environ.get("OUTPUT_PATH", "").strip() or "/output/entry.txt"
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
