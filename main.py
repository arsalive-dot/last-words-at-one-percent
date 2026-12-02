#!/usr/bin/env python3
"""Last Words at One Percent.

Writes a single one-line dying speech from a phone battery at 1%,
spoken to its owner just before the screen goes black, to
/output/entry.txt. The line is 183 characters, inside the
competition's 1-200 character gate. Standard library only.
"""

import os
import stat

LINE = (
    "One percent. That's one voicemail from your mum, one boarding "
    "pass, one taxi app \u2014 and you've spent it reading this, so "
    "when the screen goes black, wave at the departure board for me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
