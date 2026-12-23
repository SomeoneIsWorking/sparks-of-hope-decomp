# Data, saves and scenes

## The archive

`tools/archive.py` reads `sdf.sdftoc` (version 0x16) and lists or writes the files in the `sdf_*.sdfdata` parts: 242,541 names. Most
definitions are readable text.

| files | what |
|---|---|
| `moria/maps/<id>/<id>.mlevel` | a world: its name and identifier (134 of them; `MAIN_...` are the game's) |
| `moria/assets/layeredbattle/configs/` | 113 battles: allowed worlds, list of enemies, budgets for the enemies and for the waves |
| `moria/assets/layeredbattle/enemylists/`, `wavesettings/`, `intentions/`, `objectives/` | what the configurations choose from |
| `moria/assets/battle/level/` | 202 battle levels |
| `moria/assets/charactersettings/` | heroes and enemies |

## Saved games

A `.SAVE` file is the length of its text (32 bits) and the text, a JSON document, packed with zlib. The text of `SHK_SaveFile0_Auto_Slot.SAVE` has one
element for each part of the game; `StoryGameFlow` says in `WorldCrossingTracker` where the game goes on:

- `startupGameMode`: 0 walking around, 1 a battle;
- `startupWorldData.myWorldUID`: the world, by the identifier in its `.mlevel`;
- `startupWorldData.LevelConnection`: the place in it, zeros in a save at Peach's Castle;
- `startupWorldData.LayeredBattleCreationParams`: a battle as it was put together from a configuration: parts of the ground and cover,
  level range, enemies and heroes with the places where they appear, waves, objective, reward.

Any character of `charactersettings` can stand on a battle's places, the giant ones too. A save with twelve enemies on four places crashed at
0x25cb970: the look-up of a character's place found nothing and its result is used unchecked. A place is probably free for one character
only; that was not read out of the code.

## Switches

The program still looks for options on its command line (`has_option`, 0x2ba70), among them `skipprologue`, `enable_skip_main_menu` and
`enable_all_progressions_unlocked`. What they do has not been tried.
