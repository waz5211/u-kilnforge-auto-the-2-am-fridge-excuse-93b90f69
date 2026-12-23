"""Write the 2 AM fridge excuse to the entry file.

The joke flips the blame: the fridge is not confessing, it is covering
for its owner, who raided the snacks two minutes earlier and swore it
to secrecy. "I kept my cool" works twice -- the fridge stayed silent
under interrogation, and staying cold is literally its whole job. The
precise timestamp makes the accusation feel like sworn testimony.
"""

import os

LINE = "You ate them at 1:58, then swore me to secrecy; I kept my cool."


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
