#!/usr/bin/env python3
"""One-line excuse from a washing machine that ate one sock.

First person, the machine's own voice, no title and no surrounding
quotes. Cliches avoided: sock portal, the dryer did it, sock heaven.
Angle: after years of coins, hair ties and a wedding ring, the
argyle sock on the gentle cycle reads as the first tip it was ever
given. Punchline lands in the back half; 146 of 160 characters.
"""
import os

TEXT = (
    "I ate the argyle sock on the gentle cycle. You have fed me coins, "
    "hair ties and a wedding ring for years, so I assumed this one was "
    "finally a tip."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.startswith("I "), TEXT
    assert not TEXT.startswith('"') and not TEXT.endswith('"'), TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
