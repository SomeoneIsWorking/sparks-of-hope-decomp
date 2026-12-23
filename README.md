# Mario + Rabbids Sparks of Hope decomp

Reverse engineering of **Mario + Rabbids Sparks of Hope** (Nintendo Switch, update 1.6.2225577): a symbol map, notes on how
the game works, and the tools that produced them. No matched C yet.

A PC port in the making, not public yet, uses this repository as a submodule.

## Bring your own game

No game bytes are committed here. The tools take the unpacked `main` module of the player's own copy, identified in
[docs/prior-art.md](docs/prior-art.md); its segments are laid out from address 0, as the console loads them.

## Progress

| module | functions | in matched C | named | described by a note |
|---|---|---|---|---|
| `main` | 384,325 | 0 (0%) | 50 (0.0130%) | 26 (0.0068%) |

## Layout

| path | what |
|---|---|
| `config/symbols/main.txt` | the symbol map: name, address in `main`, type, note (splat's `symbol_addrs` format) |
| `config/images.toml` | the module's sections, for tools that make constants from the map |
| `docs/notes/` | how the game works, per subsystem |
| `docs/re-frontier.md` | the ordered RE evidence chain |
| `docs/prior-art.md` | other work on this build |
| `tools/archive.py` | lists the files in the game's data archive, or writes some of them |
| `tools/progress.py` | counts the Progress section |

Licence: MIT. Built with AI assistance (Claude and other LLMs). Not affiliated with Nintendo or Ubisoft.
