#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Writes exactly one loading screen tip, a single sentence about
surviving everyday adult life, to /output/entry.txt. The tip keeps
the loading screen voice: second person, short, fake helpful, with
one clean turn at the end.
"""

import os

TIP = (
    "Tip: floss the night before the dentist and rehearse "
    "'twice a day' while your gums testify against you."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
