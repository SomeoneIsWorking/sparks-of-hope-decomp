# The settings screen

What the screen shows is data; read from the archive (`tools/archive.py`), not yet tried by changing it.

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

Open: where the program keeps the value of an entry and whether it accepts an identity it does not know
(`Moria::Features::OptionSettings`, `UI:GetBaseSettingComponentInfoNode`).
