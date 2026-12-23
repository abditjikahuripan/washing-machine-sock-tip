#!/usr/bin/env python3
"""Finally, a Tip: the washing machine explains the missing sock.

No portal, no dryer-blaming, no sock heaven. The machine keeps a
ledger instead: years of coins, hair ties and one wedding ring went
in unthanked, so an argyle sock on the gentle cycle could only be
read one way, as payment at last. The twist is the final word.
"""
from pathlib import Path

CONFESSION = (
    "I ate the argyle sock on the gentle cycle. You have fed me coins, "
    "hair ties and a wedding ring for years, so I assumed this one was "
    "finally a tip."
)


def output_folder() -> Path:
    shared = Path("/output")
    return shared if shared.is_dir() else Path(".")


def emit() -> None:
    # Brief limits: one line, 160 characters at most, first person,
    # no title and no quotation marks wrapped around the excuse.
    assert len(CONFESSION) <= 160
    assert "\n" not in CONFESSION
    assert CONFESSION.startswith("I ate ")
    assert '"' not in CONFESSION
    folder = output_folder()
    for filename in ("entry.txt", "entry.md"):
        (folder / filename).write_text(CONFESSION + "\n",
                                       encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    emit()
