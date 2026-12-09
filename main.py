"""Commit message after a 'small refactor' touched 214 files.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (or next to
this script when the variable is unset). The brief asks for exactly
one line of commit voice, so the script refuses to write anything
that is not a single line.
"""

import os
import sys

LINE = (
    "refactor: tidy up a couple of files "
    "(214 changed, 0 explained, all tests passing, please do not ask)"
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    if "  " in LINE or LINE != LINE.strip():
        print("entry must not contain double spaces or stray whitespace",
              file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry must not be empty", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print("wrote %d-character entry to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
