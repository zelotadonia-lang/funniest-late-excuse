#!/usr/bin/env python3
"""Write one late excuse, exactly one sentence, to /output/entry.txt.

The bounty wants a single funny sentence. This script keeps that
sentence as a constant, makes sure it fits the allowed length, and
then puts it in the output file byte-for-byte, nothing added.
Running it twice gives the same file both times; no randomness,
clock, or input is involved.
"""

import os
import tempfile

DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")

SHORTEST = 1
LONGEST = 199

SENTENCE = (
    "Sorry I'm late, I waved at a stranger I thought was my boss, "
    "he waved back, and now I'm the new godfather of his twins."
)


def fits(sentence):
    """True when the sentence is within the judge's length window."""
    return SHORTEST <= len(sentence) <= LONGEST


def publish(sentence):
    """Store the sentence at DEST_FILE, safely and readably.

    The sentence is first written to a scratch file in the same
    folder, then that scratch file is renamed over the destination.
    A rename inside one folder is atomic, so a reader never catches
    a half-written entry. The scratch file gets mode 0644 before
    the rename, because mkstemp creates it 0600 and the grader
    might read the entry as a different user.
    """
    if not fits(sentence):
        raise ValueError(
            "sentence is %d characters, allowed range is %d-%d"
            % (len(sentence), SHORTEST, LONGEST)
        )
    os.makedirs(DEST_DIR, exist_ok=True)
    fd, scratch = tempfile.mkstemp(dir=DEST_DIR, prefix="entry-", suffix=".part")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(sentence)
        os.chmod(scratch, 0o644)
        os.replace(scratch, DEST_FILE)
    except BaseException:
        try:
            os.unlink(scratch)
        except OSError:
            pass
        raise


def run():
    publish(SENTENCE)


if __name__ == "__main__":
    run()
