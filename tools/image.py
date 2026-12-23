"""The unpacked program module the tools read, and its unwind table."""

import argparse
import pathlib
import struct


def add_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("image", type=pathlib.Path, help="the unpacked main module (its segments laid out from address 0)")


def function_starts(image: bytes) -> list[int]:
    """Entries of the module's sorted unwind table (.eh_frame_hdr)."""
    module = struct.unpack_from("<I", image, 4)[0]
    if image[module : module + 4] != b"MOD0":
        raise SystemExit("not an unpacked module: no MOD0 header")
    table = module + struct.unpack_from("<i", image, module + 16)[0]
    if image[table : table + 4] != bytes.fromhex("011b033b"):
        raise SystemExit("the unwind table has an unknown form")
    count = struct.unpack_from("<I", image, table + 8)[0]
    entries = struct.iter_unpack("<ii", image[table + 12 : table + 12 + 8 * count])
    return [table + start for start, _ in entries]
