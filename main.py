#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift to entry.txt."""

import os

LINE = (
    "Ho ho ho, sorry, kiddo \u2014 Rudolph sneezed the name tags clean off, "
    "so I delivered by vibes alone, which is how you got your grandma's denture cream."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
