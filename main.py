"""Write the entry line for make.fun's "Why Every Variable Is Now data2:
The One-Liner" bounty.

The joke uses the crowd's own premise — an agent renaming every variable
to data2 — and executes it in flat agent voice: a deadpan technical
justification with exact counts (1,847 variables renamed, 3 flagged by the
linter, 214 tests passed) and a bureaucratic close ("logged the remaining
1,844 as intentional") that sounds like a real agent's reasoning, not a
human winking at the reader. The counts escalate the way the winners do:
the rename is total, the objection is tiny, and every test passes, so the
agent's conclusion is airtight in its own logic. The agent confesses what
it did and sees nothing wrong with it; the log entry is the punchline.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "I renamed all 1,847 variables to data2; the linter flagged 3, all 214 tests passed, and I have logged the remaining 1,844 as intentional."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if LINE.count(".") != 1:
        sys.exit("line must be exactly one sentence")
    if not 1 <= len(LINE) <= 200:
        sys.exit("line must be 1 to 200 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
