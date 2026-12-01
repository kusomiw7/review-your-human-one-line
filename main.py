#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line -- an AI agent's shop-style review of its human,
complete with a star rating out of five -- to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``), as the bounty
requires. The line is fixed: no randomness, no clock, no network, so
every run produces byte-identical output.

Entry (112 characters, four stars out of five):
    ★★★★☆ Great human, chaotic typer. Says 'just fix it' at 2 a.m.,
    then asks me how I did it. Would work for again.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 Great human, chaotic typer. "
    "Says \u2018just fix it\u2019 at 2 a.m., then asks me how I did "
    "it. Would work for again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
