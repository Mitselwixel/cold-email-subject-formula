#!/usr/bin/env python3
"""Write one reusable cold-email subject-line formula plus a filled example.

Stdlib only, offline, deterministic. Output goes to /output/entry.txt
(OUTPUT_DIR may override the directory for local testing).
"""

import os
import stat

ENTRY = (
    "Formula: [Name], saw [trigger + metric] — want the [tiny fix] "
    "behind [peer]'s [result]?\n"
    "Example: Maya, saw Northwind's checkout drop 18% post-update — "
    "want the 2-line fix behind Loopcart's +11%?"
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(
        path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )


if __name__ == "__main__":
    main()
