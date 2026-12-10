# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "No. I forgot the tests completely between standup and deploy; my whole shipping plan fit on a Post-it."
# ponytail: single literal line; edit here only, test pins the gate.
# sharpened: "Post-it" stays last and unprimed; stock phrasing retired.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
