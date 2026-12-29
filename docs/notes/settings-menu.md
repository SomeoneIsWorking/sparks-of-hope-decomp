# The settings screen

What the screen shows is data; read from the archive (`tools/archive.py`) and tried by changing it in a running game.

| file | what |
|---|---|
| `moria/assets/ui/_fruits/settingmenu.fruit` | the types: seven categories, four kinds of entry, the list of entries (`SettingComponentIdentity`, an enum the program reads from here) |
| `moria/assets/ui/menusettings_default.mmenusettings` | readable text; `SettingMenuSettings` lists each category's entries |
| `moria/ui/graphs/ui_graph_menu_optionsmenu_settings.muigraph` | how the screen is drawn (binary, `BV25`) |
| `moria/assets/avscripts/ui_avs_menu_optionsmenu.mavscript` | what the buttons do (binary) |
| `moria/ui/spritesheets/ui_input_filled_ss_01.spritesheet` | the button pictures by name, all in one texture, `moria/baked/mixed/ui/switchcontrols/ui_input_filledbtn_spritesheet_01.dds` (ASTC) |

An entry has an identity, a title, and by its kind a number of choices with a text and a description for each (`Selector`), a bar
(`ProcessBar`), steps (`PelletBar`) or a button (`InputBox`). Every text carries its English wording and the identifier that
`moria/localization/packages/<language>/menus.locpack` translates.

`LanguageAndText` is a category with an identity (`MenuLanguage`) but no entries in the list. The game has its own five volumes (music,
ambience, effects, voices, interface) and speaker setup.

In the list every text must have all its fields. An empty `contextComment` is fine, a missing one makes the game drop the whole list, and
so does a line without its carriage return.

## How a card gets its value

Both scripts are compiled graphs (`BV2`, below): 3515 nodes in the menu's script, 1516 in the screen's.

- The screen's graph has a node `native:EnumMultiSelect` over `SettingComponentIdentity` with an input for each identity; most read the
  current value with `GameElement:GetAVData`. Its output lights the bar and picks the texts.
- A press to either side reaches the menu script's labels `VALUE_DECREMENT` and `VALUE_INCREMENT`. Each leads to one
  `native:EnumMultiSelectImpulse` (nodes 232 and 260), whose output for an identity reads the value, checks the range and writes it
  with `GameElement:SetAVData` or sends it with `LogicController:TriggerInput`. Then the sound of a change is played (node 1533).
- A confirm press on a card reaches another `EnumMultiSelectImpulse` over the identities, with only outputs 6 and 28 (`InsertCode`) wired.
- The picture of an `InputBox` and its prompt ("Nintendo eShop", text `42DF987D6253ED28` `0004D3E4DD548136`) are chosen by identity too; without a
  wired input the picture is black. Its description is looked up for every picture, unlike the words of a `Selector`.
- `SpeakerSetup` and `MenuLanguage` are wired but not in the list: a card for them works. `ColorBlind`, `SubtitleBackground`,
  `BoatSteering` and `Vehicle` are not wired: a card for them shows and stays at its first choice.
- `UI:PauseMenuActionTracking` only counts for statistics.

The program reads the list of identities from the text of `settingmenu.fruit`, so a name added there is known everywhere. The compiled nodes
have pins for the 32 of the game only and take the first, `None`, for a later one.

The screen finds an item of `SettingMenuSettings` by its place in the list, not by its category.

## The pause menu

`PauseMenuSettings` in `menusettings_default.mmenusettings` has a list of rows for each situation (`PauseMenuMode`): eight in the game, seven in the third
add-on. A row (`PauseMenuItem`) has a name and a type; without one it is Resume. The game and each add-on have a file of their own, so four are read.
The types are the enum `PauseMenuItemType` in `moria/assets/ui/_fruits/pausesettings.fruit`.

- `ui_graph_menu_pausemenusummary.muigraph` draws the rows, however many the list has.
- `ui_avs_menu_optionsmenu.mavscript`: a press looks the type up in a list of those with a question (2550) and opens it, or goes on at once for a type that
  is not there. The answer reaches `EnumMultiSelectImpulse` 2434 over the type, whose outputs do what the row says.
- The question's words are chosen by the type.
- `FleeToPlanet` is in all of these and has the question `42DF987D62136E77` `00014A6628F255A6`, but no list uses it: the row for fleeing a battle
  is a `QuitToPlanet` with another name.
- `ui_cp_avs_menu_pause_modifypausemenuitems` only takes Photo Mode and Ubisoft Connect out of the list.

## Nodes in memory

The loaded script numbers its nodes differently from the file, and not always alike: the same nodes had other numbers when the
menu was opened from the pause menu. They have to be found by their wires:

- The script is at `[[pins + 0x828] + 0x40] + 0x18`, with `pins` the second argument of a running node (`pins + 0x20` on are pointers to the
  values of its pins, null for one that is not wired).
- `+0xA0`: an entry of 0x28 bytes for each node; the halfword at 6 is one past its last step, and that step is the node itself.
- `+0xB0`: 8 bytes for each step, first the place of its record from `[script + 0xD8]`.
- A record: the node's object, at 0xA the count of pins, from 0xC a halfword for each: a place in the constants at `[script + 0xB8]`
  (values of 0x20 bytes, their count a halfword 0x10 before them), above that count in variables, 0xFFFF for none.
- A value: its kind in the lowest 12 bits at 0x1E; bit 4 at 0x1F says that it is a pointer to the real one. Of an output that carries an
  impulse: pairs of halfwords (node, input), their count at 0x18; from seven on a pointer to them.

A press to the left and one to the right have an `EnumMultiSelectImpulse` over `SettingComponentIdentity` each, the only two with output 4
(experience) wired. It leads to an `ImpulseSelect`; for the left one its outputs 2 and 3 are wired (file 657), for the right one only 2
(file 369). The sound of a change comes from an `ImpulseAny` of 26 pins behind them, one for each side (file 1533, 1151).
A confirmed reset (label `RESET_CURRENT_CATEGORY_DATA`, file 202) goes through an `EnumMultiSelectImpulse` over `SettingMenuCategory`
(file 305), the only one with outputs 3, 4, 5, 6, 8 and 9 wired: 4 is Controller, 8 is Interface.

## The sheet of buttons

1024x1024, eight by eight cells of 128, ASTC 5x5, eight levels, block-linear. The names and places are in the sprite sheet file.
White cells are used, pink ones are leftovers of the game's makers.

## The icons of the sections

`moria/baked/mixed/ui/menu/ui_menu_settings_icons_ss.dds`: 512x512, ASTC 5x5, cells of 100, five across. Controller is the third cell
(200, 0), its coloured picture the fourth. A Pro Controller (200, 200) is there too.

`myIcon` of an `InputBox` names one by a number that the engine makes from the sprite's name while it loads
`moria/ui/spritesheets/ui_menu_settings_icons_ss.spritesheet`. In memory the number stands before the four corners of the picture, in the sheet's
order:

| Name | Number | Name | Number |
|---|---|---|---|
| `Gameplay` | -1724307364 | `Interface` | -1025525956 |
| `Controller` | 1740332590 | `Online` | 886565089 |
| `Camera` | 214186245 | `Controller_ProController` | 813784644 |
| `Sound` | -1160828180 | `Eshop` | -555909736 |

## The BV2 files

`tools/script.py` lists the nodes of one. `ff 'BV2'`, then numbers. A number's lowest two bits give its size: 0 one byte, 1 two, 2 four, 3 five (the value is then the last
four bytes); the rest is the value.

1. Six numbers: version, count of strings, count of containers, then three sizes.
2. For each string its length times two, plus one for a key; then the strings, each ended by a zero.
3. The containers in order; one byte for each at the end of the file gives its kind.

| kind | content |
|---|---|
| `00` | count of items, count of pairs, the items, the keys, the values |
| `08`, `18`, `20` | one number |
| `48`, `50` | two numbers |
| `38` | three numbers |
| `28`, `30`, `58`, `60` | four numbers |

A value's lowest two bits: 3 a container (its number plus three; 0, 1 and 2 are none, true and false), 2 a string (number times eight),
otherwise a number. The last container is the root.
