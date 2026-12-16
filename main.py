#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic prediction about ordinary life in 2030
to /output/entry.txt. The gate: UTF-8 text, 1-160 characters.
"""

import os

# The fridge does the shopping now; the midnight fridge-stare survives.
# "Since dinner" is the sting: nothing has changed, and he checks anyway.
LINE = (
    "In 2030 your fridge orders the milk itself, and you'll still "
    "check it at midnight hoping something new appeared since dinner."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
