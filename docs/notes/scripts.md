# Scripts: waits

A loaded script (`.mavscript`, `.mlogicscript`) is run by a runner object. Type names are from the program's own type information.

| runner | what |
|---|---|
| +0x40, +0x48 | the queue of waits and their number; 16 bytes each: the node's number (4), when it wakes (8, at +8) |
| +0x78 | the lock of that queue |
| +0x138 | the clock given to the last update, in ms |

The update (0x6c3604: x0 = the runner, x1 = the time) locks the queue at `script_runner_wake` and wakes every node whose time is before the
clock. What is added meanwhile goes into a second queue at +0xa0 and joins at the end.

`Core_ScriptDelayNode` (`Script:Delay`, methods at 0x73ebdb8, run at 0x6c5900) holds an impulse back:

| node | what |
|---|---|
| +0x20 | its runner |
| +0x28 | its number |
| +0x30, +0x38 | what it holds back and how many; 16 bytes each, the first 8 are when it is let go |

At `script_delay_wait` it puts the impulse there and itself into the runner's queue. When woken it lets go of what is due by the same clock, so
ending a wait early takes both times.

## The opening

`moria/assets/avscripts/ui_avs_bootsequence.mavscript` shows the epilepsy warning (10 s), the Ubisoft film (5 s) and the Snowdrop film (6.1 s), with
waits of about 1 s between them. All of these are `Script:Delay` nodes of one runner, and the only ones that wait during `BootGameState`. The
films do not decide when they end. A press of a button does nothing. With every wait at 0, `BootGameState` still goes on only when its own loading
is done.

## The cards about unlocked add-ons

`moria/assets/avscripts/ui_avs_menu_bootsequence_mainmenu.mavscript` shows a card for each new "content banner" after the press at the title, from its label
`DISPLAY DLC UNLOCK POPUP9a9b` on, and then goes on to the saved files. With none it goes there at once. The banners seen are in the profile's
save (`SHK_Profile.SAVE`, `ProfileDataSaveCallbacks`, `myDiscoveredContentBanners`).

The function at 0x2a62920 gives the menus their data. At `new_content_banners_count` it reads how many new banners there are, for the value
`[AV][Internal] NewContentBanners`; the banners themselves are at +0x58 of the same object.
