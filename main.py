#!/usr/bin/env python3
"""Write one funny excuse for running late to the entry output file.

The joke: a houseplant that has silently witnessed everything finally
stages an intervention, and its owner cannot walk out mid-presentation
because the plant has brought receipts.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my houseplant staged an intervention, "
    "and I couldn't leave until it finished presenting all its receipts."
)


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, falling back to ./output/entry.txt."""
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
