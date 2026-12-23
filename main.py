#!/usr/bin/env python3
"""Washing machine sock excuse, one line, first-person machine voice.

Cliches avoided: sock dimension/portal, dryer did it, sock heaven,
the pair ran away, lint tax. Angle: petty specific grudge — the owner
has fed the machine coins, hair ties and a wedding ring for years,
so the argyle sock read as a tip. Twist lands in the last word.
146/160 chars, one line, no title, no surrounding quotes.
"""
import os

TEXT = (
    "I ate the argyle sock on the gentle cycle. You have fed me "
    "coins, hair ties and a wedding ring for years, so I assumed "
    "this one was finally a tip."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
