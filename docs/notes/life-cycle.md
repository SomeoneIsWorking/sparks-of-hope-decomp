# The stages of the game

`Moria::Features::GameLifeCycle` holds a state machine whose current stage is an object at `+0x10`. Names are from the program's own type
information. A stage has four methods: destroy, destroy and free, run (once a picture), choose the next. `GameLifeCycleFSM` calls the
last two for its current stage in one place (`life_cycle_stage_ran`), in this order: choose the next, then run whatever is current.

| Stage | What goes on |
|---|---|
| `BootGameState` | start-up; a machine of its own loads save metadata, profile, slot, storyline and the menu's world |
| `MainMenuGameState` | title and main menu; a machine of its own, `MainMenuFSM` (`main_menu_stage_ran`) |
| `PrepareGameState` | a saved or new game loads |
| `InGameState` | play |
| `DestroyGameState` | the way back to the menu |

Within the main menu, `MainMenuUpdateState` is the one that takes input. Its data is at `+8`; it ends when the byte at `+0x39` of that is set.
`MainMenuGameState` then reads a slot from `+0x3c` of the same data if the byte at `+0x40` is set. The program sends an `ExitMainMenuRequest`
for it; what writes those bytes is not found yet.

Tried in the running game: with the slot at `+0x3c` and both bytes set from outside, the title screen goes straight into the saved file.
