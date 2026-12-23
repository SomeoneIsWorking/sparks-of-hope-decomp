# Mario + Rabbids Sparks of Hope decomp

Reverse engineering of **Mario + Rabbids Sparks of Hope** (Nintendo Switch, update 1.6.2225577): a symbol map, notes on how
the game works, and the tools that produced them. No matched C yet.

[sparks-of-hope-revamped](https://github.com/SomeoneIsWorking/sparks-of-hope-revamped), a PC port, uses this repository as a
submodule.

## Bring your own game

No game bytes are committed here. The tools take the unpacked `main` module of the player's own copy, identified in
[docs/prior-art.md](docs/prior-art.md); the port's `tools/survey_modules.py` unpacks it.

## Progress

| module | functions | in matched C | named | described by a note |
|---|---|---|---|---|
| `main` | 384,325 | 0 (0%) | 8 (0.0021%) | 7 (0.0018%) |

## Layout

| path | what |
|---|---|
| `symbols/main.csv` | the symbol map: address in `main`, kind, name, note |
| `docs/notes/` | how the game works, per subsystem |
| `docs/re-frontier.md` | the ordered RE evidence chain |
| `docs/prior-art.md` | other work on this build |
| `tools/progress.py` | counts the Progress section |

Licence: MIT. Built with AI assistance (Claude and other LLMs). Not affiliated with Nintendo or Ubisoft.
