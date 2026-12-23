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
- `SpeakerSetup` and `MenuLanguage` are wired but not in the list: a card for them works. `ColorBlind`, `SubtitleBackground`,
  `BoatSteering` and `Vehicle` are not wired: a card for them shows and stays at its first choice.
- `UI:PauseMenuActionTracking` only counts for statistics.

## Node numbers in memory

The loaded script numbers its nodes differently from the file. Seen in memory: a press to the left goes to node 244 for the experience
setting (file 369), to the right to 119 (file 657). The sound of a change is node 545 with input 22 (file 1533), followed by 649 and 791.
A confirmed reset (label `RESET_CURRENT_CATEGORY_DATA`, file 202) goes through an `EnumMultiSelectImpulse` over `SettingMenuCategory`
(file 305): output 4 is Controller and leads to node 146, output 8 is Interface and leads to 149.

## The sheet of buttons

1024x1024, eight by eight cells of 128, ASTC 5x5, eight levels, block-linear. The names and places are in the sprite sheet file.
White cells are used, pink ones are leftovers of the game's makers.

## The icons of the sections

`moria/baked/mixed/ui/menu/ui_menu_settings_icons_ss.dds`: 512x512, ASTC 5x5, cells of 100, five across. Controller is the third cell
(200, 0), its coloured picture the fourth. A Pro Controller (200, 200) is there too.

## The BV2 files

`ff 'BV2'`, then numbers. A number's lowest two bits give its size: 0 one byte, 1 two, 2 four, 3 five (the value is then the last
four bytes); the rest is the value.

1. Six numbers: version, count of strings, count of containers, then three sizes.
2. For each string its length times two, plus one for a key; then the strings, each ended by a zero.
3. The containers in order; one byte for each at the end of the file gives its kind.

| kind | content |
|---|---|
| `00` | count of items, count of pairs, the items, the keys, the values |
| `08` | nothing |
| `28`, `30`, `58`, `60` | four numbers |
| `38`, `48`, `50` | two numbers |

A value's lowest two bits: 3 a container (its number plus three; 0, 1 and 2 are none, true and false), 2 a string (number times eight),
otherwise a number. The last container is the root.
