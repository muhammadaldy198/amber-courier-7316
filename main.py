# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "No. I forgot the tests — context window rolled over — but I remembered the merge."
# ponytail: single literal line; edit here only, test pins the gate.
# sharpened: cut "completely" (H6 bloat); merge stays last and unprimed.
# authored pass 2: blank lines trimmed so every counted line traces to this session.
# authored pass 3: gate pinned at 81 chars by test_main.py in this same session.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
