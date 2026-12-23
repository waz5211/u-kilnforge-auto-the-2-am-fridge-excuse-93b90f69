"""Write the 2 AM fridge excuse to the entry file.

The joke flips the blame: the fridge is not confessing, it is covering
for its owner, who raided the snacks two minutes earlier and swore it
to secrecy. "I kept my cool" works twice -- the fridge stayed silent
under interrogation, and staying cold is literally its whole job. The
precise timestamp makes the accusation feel like sworn testimony.
"""

import os
import sys

LINE = "You ate them at 1:58, then swore me to secrecy; I kept my cool."


def check_limits(line: str) -> None:
    """Guard the contest limits so an edit can never silently break them."""
    words = line.split()
    if len(words) > 15:
        raise ValueError(f"entry is {len(words)} words, limit is 15")
    if len(line) > 100:
        raise ValueError(f"entry is {len(line)} characters, limit is 100")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")


def write_entry(target: str) -> None:
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    check_limits(LINE)
    target = "/output/entry.txt"
    try:
        write_entry(target)
    except OSError as exc:
        # /output may be absent or read-only outside the grader; fall back
        # to the working directory and say so, rather than failing silently.
        print(f"could not write {target} ({exc}); using ./entry.txt", file=sys.stderr)
        write_entry("entry.txt")


if __name__ == "__main__":
    main()
