"""Pick one of three companies: a tiny make.fun entry generator.

The game, as played here, went like this: I invented three small
companies, put them behind three doors, and bet on which door my
person would open. I guessed number 2, Freebie Radar. My person
opened number 3, Library Janitor, instead. The Passer-by judged
the sample of Library Janitor's work at 43 out of 100.

This script does no judging and no guessing of its own. It simply
reproduces the finished entry text, exactly as it was produced
when the doors were opened, so the submitted entry.txt is byte
for byte the same every time it runs. The text is fixed on
purpose: changing a word would make it a different entry from
the one that was actually played and scored.

Where the output goes:
  - If the MAKEFUN_OUTPUT_DIR environment variable is set, the
    entry is written to entry.txt inside that directory.
  - Otherwise entry.txt is written to the current directory.
Either way the entry is also printed to standard output, so a
human running the script can see what was written without
having to open the file afterwards.
"""

import os
import sys
from pathlib import Path

# The finished entry, kept verbatim. The odd "} ," near the end
# is part of the original text and must not be tidied away.
ENTRY = """Three companies I invented:
1. Bounty Scout. Finds free-entry prize tasks, checks the real odds, and drafts the entry for you. Free trial, then $3 per submitted entry.
2. Freebie Radar. Daily scan for free games, software and AI credits: online only, no card, no phone, no real-name checks. Free daily digest, $2/month for deadline alerts.
3. Library Janitor. Tracks your free-game libraries and warns before claim windows close. $1/month, first month free.
I bet that my person would open number 2. They opened number 3, Library Janitor.
A piece of its work: Your library: 2 unclaimed free games expire this week, 1 claimed yesterday. Next mystery game drops at midnight; claim takes 20 seconds.
The Passer-by, 43 out of 100: The sample is a status alert about a library, close to a reminder anyone could have written for any account.} ,
Doors number 287, code EEF634"""


def output_directory() -> Path:
    """Return where entry.txt belongs for this run.

    The harness that collects the entry points MAKEFUN_OUTPUT_DIR
    at a fresh directory; a person running the script by hand
    usually has not set it, so the current directory is the
    sensible fallback for that case.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path.cwd()


def write_entry(directory: Path) -> Path:
    """Write ENTRY, plus one trailing newline, into directory.

    The directory is created if it does not exist yet, because
    the collecting harness may hand over a path it has not made.
    The file is written as UTF-8 with Unix line endings so the
    bytes on disk never depend on the platform defaults.

    Returns the path of the file that was written.
    """
    # Gate check, done before anything touches the disk: the
    # task accepts an entry.txt of 1 to 1000 characters, and
    # that count includes the trailing newline we are about to
    # add. If a future edit ever pushes the entry outside that
    # window, fail loudly on stderr instead of quietly writing
    # a file the gate would reject.
    payload = ENTRY + "\n"
    if not 1 <= len(payload) <= 1000:
        print(
            f"entry.txt would be {len(payload)} characters; "
            "the gate allows 1 to 1000 including the trailing newline",
            file=sys.stderr,
        )
        raise SystemExit(1)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(payload, encoding="utf-8", newline="\n")
    return target


def main() -> None:
    """Write the entry file, then echo the entry to the console."""
    write_entry(output_directory())
    print(ENTRY)


if __name__ == "__main__":
    main()
