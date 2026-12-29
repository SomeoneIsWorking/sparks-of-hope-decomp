"""Lists the nodes of a compiled script or graph of the game (.mavscript, .mlogicscript, .muigraph) from the player's own copy.

One line for each node: its number, its type and fields, the pins it reads ("in PIN:NODE.PIN", with "!" for an impulse) and
where its impulses go ("=> PIN:NODE.PIN"). The format is described in docs/notes/settings-menu.md, "The BV2 files".
With --reads or --leads it prints one node and, indented, what flows into it or what it sets off.
"""

import argparse
import json
import pathlib
import re
import struct
from collections import defaultdict

MAGIC = b"\xffBV2"
SCALARS = {0x08: 1, 0x18: 1, 0x20: 1, 0x28: 4, 0x30: 4, 0x38: 3, 0x48: 2, 0x50: 2, 0x58: 4, 0x60: 4}


class Numbers:
    def __init__(self, raw: bytes, at: int):
        self.raw, self.at = raw, at

    def next(self) -> int:
        kind = self.raw[self.at] & 3
        if kind == 3:
            self.at += 5
            return struct.unpack_from("<I", self.raw, self.at - 4)[0]
        size = 1 << kind
        self.at += size
        return int.from_bytes(self.raw[self.at - size : self.at], "little") >> 2


def read(raw: bytes):
    if not raw.startswith(MAGIC):
        raise SystemExit("not a script: it does not start with BV2")
    numbers = Numbers(raw, len(MAGIC))
    _, string_count, container_count, *_ = [numbers.next() for _ in range(6)]
    strings = []
    for length in [numbers.next() >> 1 for _ in range(string_count)]:
        strings.append(raw[numbers.at : numbers.at + length].decode("utf-8", "replace"))
        numbers.at += length + 1
    containers = []
    for kind in raw[len(raw) - container_count :]:
        if kind == 0:
            items, pairs = numbers.next(), numbers.next()
            containers.append([[numbers.next() for _ in range(count)] for count in (items, pairs, pairs)])
        elif kind in SCALARS:
            containers.append(tuple(numbers.next() for _ in range(SCALARS[kind])))
        else:
            raise SystemExit(f"a container of the unknown kind {kind:#x}")
    if numbers.at != len(raw) - container_count:
        raise SystemExit("the containers do not end where their kinds begin")

    def value(packed: int):
        tag, rest = packed & 3, packed >> 2
        if tag == 3:
            return (None, True, False)[rest] if rest < 3 else container(rest - 3)
        return strings[packed >> 3] if tag == 2 else rest

    def container(number: int):
        found = containers[number]
        if isinstance(found, tuple):
            return found
        items, keys, values = found
        table = {str(value(key)): value(item) for key, item in zip(keys, values)}
        listed = [value(item) for item in items]
        return {"items": listed, **table} if table and listed else table or listed

    return container(len(containers) - 1)


def listing(script) -> list[str]:
    runner = script["runner"]
    names = {tuple(entry["varId"]): entry["name"] for entry in runner["exec"].get("variables", [])}
    leads, reads = defaultdict(list), defaultdict(list)
    for wire in runner["data"]:
        node, pin = wire["source"]
        for to, to_pin in wire["dests"] if "dests" in wire else [wire["dest"]]:
            impulse = wire["type"] == "impulse"
            reads[to].append((to_pin, "!" if impulse else "", node, pin))
            if impulse:
                leads[node].append((pin, to, to_pin))

    def field(content) -> str:
        if isinstance(content, tuple) and content in names:
            return names[content]
        return json.dumps(content) if isinstance(content, (dict, list, tuple)) else str(content)

    lines = []
    for number, node in enumerate(runner["nodes"]):
        fields = " ".join(f"{key}={field(content)}" for key, content in node.items() if key != "type")
        inputs = " ".join(f"{pin}{mark}:{source}.{output}" for pin, mark, source, output in sorted(reads[number]))
        outputs = " ".join(f"{pin}:{to}.{to_pin}" for pin, to, to_pin in sorted(leads[number]))
        lines.append(f"{number} {node['type']} {fields} | in {inputs} | => {outputs}")
    return lines


def print_tree(lines: list[str], node: int, depth: int, part: str) -> None:
    seen = set()

    def step(number: int, level: int) -> None:
        print("  " * level + lines[number])
        if level == depth or number in seen:
            return
        seen.add(number)
        text = lines[number].rsplit("| =>", 1)
        text = text[1] if part == "leads" else text[0].rsplit("| in", 1)[1]
        for following in re.findall(r":(\d+)\.\d+", text):
            step(int(following), level + 1)

    step(node, 0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=pathlib.Path, help="taken from the archive with archive.py")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--reads", type=int, metavar="NODE", help="what flows into a node")
    which.add_argument("--leads", type=int, metavar="NODE", help="what a node sets off")
    parser.add_argument("--depth", type=int, default=4, help="how many steps (default 4)")
    options = parser.parse_args()
    lines = listing(read(options.file.read_bytes()))
    if options.reads is not None:
        print_tree(lines, options.reads, options.depth, "reads")
    elif options.leads is not None:
        print_tree(lines, options.leads, options.depth, "leads")
    else:
        print("\n".join(lines))


if __name__ == "__main__":
    main()
