# Languages

The engine can change its language at any time, though no menu of the game does. Kingdom Battle has the same module with the same layout.

The module (`g_language_module_place` holds the address of the pointer to it) keeps a number for each of three kinds, texts, subtitles and voices:

| offset | what |
|---|---|
| `0x0c` | the language spoken |
| `0x18` | the one chosen |
| `0x24` | one forced by the command line, -1 for none |
| `0x30` | the one of the console |
| `0x40`, `0x48` | the languages and how many: 0x58 bytes each, the number at `0x08`, whether each kind has it from `0x24` |
| `0x60`, `0x68` | the console's names for them, such as `en-US`, and how many: 0x18 bytes each, the number, then the text at `0x08` |

- At the start the function before `0x6e5128` looks up the console's name in that list and fills `0x30`, for each kind by itself: the same name, else the first one
  the console's starts with. Sparks of Hope lists `en` for `en-US`.
- `Core_SelectMainLanguageNode` and its two sisters (`language_select`) only write the number at `0x18`, and at `0x24` if one is forced. The module then loads the texts by itself, and
  `Core_GetIsLoadingLanguageNode` says so while it does.
