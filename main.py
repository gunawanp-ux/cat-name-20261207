# SPDX-License-Identifier: MIT
"""Your Cat's Name and Why It's Called That entry.

Writes a single line of plain text (at most 280 characters) to
/output/entry.txt: the cat's name and the real reason behind it.
"""

import os

LINE = (
    "Printer, because he only appears when I'm in a rush, sits on my keyboard, "
    "makes a terrible noise, jams at the worst moment \u2014 and I still "
    "can't live without him."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
