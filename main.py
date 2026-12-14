#!/usr/bin/env python3
"""The Honest Excuse entry for make.fun.

One honest line to a boss: waiting for a more rested
self, who arrives and asks for an extension too.
"""

from pathlib import Path

EXCUSE_LINE = "Sorry, I kept waiting for a more rested version of me to start it; he showed up this morning and asked for an extension too."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def pick_output():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def write_result(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / RESULT_NAME
    destination.write_text(EXCUSE_LINE, encoding="utf-8")
    return destination


def main_entry():
    # One line, 124 characters, inside the 280 limit.
    try:
        write_result(pick_output())
    except OSError:
        write_result(Path(LOCAL_FOLDER))
    print(EXCUSE_LINE)


if __name__ == "__main__":
    main_entry()
