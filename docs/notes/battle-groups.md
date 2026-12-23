# Objects placed in groups of three

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`.

`battle_place_groups` (0x2d99e40, called from 0x2d9f24c) finds places in a battle for a list of objects. An object is 0x90 bytes: an identifier
of 16 bytes at +0, a second one at +0x10 and a matrix at +0x50, whose last row, the place, is at +0x80.

The objects whose second identifier matches the current unit's go on a list of pointers (`[x29-0xf8]`, its length at `[x29-0xf0]`), the rest on a second one
(`[x29-0xe8]`, `[x29-0xe0]`). The loop at 0x2d9b534 takes the first list three at a time, w24 being the index:

- places for all three were found (`[x29-0xa8]` is 3): `battle_place_groups_together` writes them;
- otherwise `battle_place_groups_single` moves the three to the second list, whose objects are placed one by one from 0x2d9ba14 on.

Neither looks at how many objects are left, so a list whose length is no multiple of three makes both use pointers behind its end. A list of
one was seen in a made-up battle with giant enemies: the first way then writes a matrix through two stray pointers.
