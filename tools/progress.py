"""Counts how much of the program is named and described, and rewrites the README's Progress section with --write.

Functions are the entries of the module's own unwind table. Prints the section.
"""

import argparse
import pathlib
import re
import sys

import image

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADING = "## Progress\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    image.add_argument(parser)
    parser.add_argument("--write", action="store_true", help="rewrite the section in README.md")
    arguments = parser.parse_args()
    starts = set(image.function_starts(arguments.image.read_bytes()))
    symbols = (ROOT / "config/symbols/main.txt").read_text()
    named = {int(text, 16) for text in re.findall(r"^\w+ = (0x[0-9a-f]+); // type:func\b", symbols, re.MULTILINE)}
    if unknown := named - starts:
        raise SystemExit("not function starts: " + ", ".join(map(hex, sorted(unknown))))
    notes = "".join(note.read_text() for note in (ROOT / "docs/notes").glob("*.md"))
    described = {int(text, 16) for text in re.findall(r"0x[0-9a-f]+", notes)} & named
    section = HEADING + f"""
| module | functions | in matched C | named | described by a note |
|---|---|---|---|---|
| `main` | {len(starts):,} | 0 (0%) | {len(named)} ({len(named) / len(starts):.4%}) | {len(described)} ({len(described) / len(starts):.4%}) |
"""
    print(section)
    if arguments.write:
        readme = ROOT / "README.md"
        text = readme.read_text()
        before, _, after = text.partition(HEADING)
        rest = after.partition("\n## ")
        readme.write_text(before + section + (rest[1] + rest[2]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
