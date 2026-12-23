"""Reads the game's data archive (sdf): lists its files, or writes some of them to a folder.

The index (sdf.sdftoc) and the parts (sdf_A_0000.sdfdata and so on) come from the player's own copy. Prints one line for each
file: its size, the part that holds it and its name.
"""

import argparse
import fnmatch
import pathlib
import struct
from dataclasses import dataclass, field

import zstandard

MAGIC = b"WEST"
VERSION = 0x16
PAGE = 0x10000
ID_BYTES = len(b"massive\0") + 0x20 + len(b"ubisoft\0")
TEXTURE_HEADER = 4 + 200


@dataclass
class Piece:
    """A run of bytes in one part, in compressed pages of 64 KiB."""

    part: int
    offset: int
    size: int
    pages: list[int]

    @property
    def part_name(self) -> str:
        return f"sdf_{'ABCD'[min(self.part // 1000, 3)]}_{self.part:04d}.sdfdata"


@dataclass
class Entry:
    name: str
    pieces: list[Piece] = field(default_factory=list)

    @property
    def size(self) -> int:
        return sum(piece.size for piece in self.pieces)


def read_index(path: pathlib.Path) -> list[Entry]:
    raw = path.read_bytes()
    magic, version, size, stored, _, parts, textures = struct.unpack_from("<4s6I", raw)
    if magic != MAGIC or version != VERSION:
        raise SystemExit(f"{path} is not an index of version {VERSION:#x}")
    at = 0x1C + ID_BYTES
    at += 1 + (0x140 if raw[at] else 0)
    at += parts * (4 + ID_BYTES) + textures * TEXTURE_HEADER
    return parse_tree(zstandard.ZstdDecompressor().decompress(raw[at : at + stored], max_output_size=size))


def parse_tree(tree: bytes) -> list[Entry]:
    """Names are a tree of shared beginnings: a piece of a name, a file, or a fork with the place of its second branch."""
    entries = []
    waiting = [(0, "")]
    while waiting:
        at, name = waiting.pop()
        while True:
            kind = tree[at]
            at += 1
            if 1 <= kind <= 0x1F:
                name += tree[at : at + kind].decode("latin-1")
                at += kind
            elif ord("A") <= kind <= ord("Z"):
                entries.append(Entry(name, read_pieces(tree, at, (kind - ord("A")) & 7)))
                break
            elif kind == 0:
                raise ValueError(f"no node at {at - 1:#x}")
            else:
                waiting.append((struct.unpack_from("<I", tree, at)[0], name))
                at += 4
    return entries


def read_pieces(tree: bytes, at: int, count: int) -> list[Piece]:
    def number(length: int) -> int:
        nonlocal at
        at += length
        return int.from_bytes(tree[at - length : at], "little")

    if count == 0:
        return []
    number(4)
    number(number(1) & 3)
    pieces = []
    for _ in range(count):
        layout = number(1)
        width = (layout & 3) + 1
        size = number(width)
        stored = number(width) if layout & 0x20 else 0
        offset = number(layout >> 2 & 7)
        part = number(2)
        page_count = (size + PAGE - 1) // PAGE
        pages = [] if not stored else [stored] if page_count <= 1 else [number(2) for _ in range(page_count)]
        pieces.append(Piece(part, offset, size, pages))
    return pieces


def read_piece(folder: pathlib.Path, piece: Piece) -> bytes:
    with (folder / piece.part_name).open("rb") as part:
        part.seek(piece.offset)
        if not piece.pages:
            return part.read(piece.size)
        out = bytearray()
        for stored in piece.pages:
            wanted = min(PAGE, piece.size - len(out))
            page = part.read(stored or wanted)
            out += page if len(page) == wanted else zstandard.ZstdDecompressor().decompress(page, max_output_size=wanted)
        return bytes(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("index", type=pathlib.Path, help="sdf.sdftoc, with the parts beside it when files are written")
    parser.add_argument("pattern", nargs="?", default="*", help="only files with such names, for example '*/worlds/*'")
    parser.add_argument("--out", type=pathlib.Path, help="write the files under this folder")
    arguments = parser.parse_args()
    for entry in sorted(read_index(arguments.index), key=lambda entry: entry.name):
        if not fnmatch.fnmatch(entry.name.lower(), arguments.pattern.lower()):
            continue
        print(f"{entry.size:>11} {entry.pieces[0].part_name if entry.pieces else '-':<20} {entry.name}")
        if arguments.out:
            target = (arguments.out / entry.name).resolve()
            if not target.is_relative_to(arguments.out.resolve()):
                raise SystemExit(f"{entry.name} would leave the folder")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"".join(read_piece(arguments.index.parent, piece) for piece in entry.pieces))


if __name__ == "__main__":
    main()
