# The size of the pictures

At start-up `main` builds the engine's display with one 64-bit value: the width in the low half, the height in the high half
(`display_size_width`, `display_size_height`). It is 1920x1080; a switch named `720p` on the program's command line makes it 1280x720.
The program never asks the console for the resolution of the display, only whether it is docked (`nn::oe::GetOperationMode`).

## The second size

The display has a second size for the console in the hand, set at `display_second_width` and `display_second_height` and handed over by
`display_set_second` (0x3f0fb4). `display_use_second` (0x3f0f58) chooses between the two.

| offset | what |
|---|---|
| +0x20 | the size in use, width in the low half |
| +0x40, +0x48 | the window's two pictures in the first size |
| +0x50, +0x58 | the same memory as textures of the second size, made again by `display_set_second` |
| +0xe0 | the number of the picture taken from the window, -1 after it is shown |
| +0xe4 | whether there is a window, +0xe8 the window |
| +0x278 | whether the second size is used |
| +0x279 | the +0x278 the window was made for |
| +0x27c, +0x284 | the first and the second size |

`performance_mode_ran` (0x3366380) runs once a turn of the main loop, on the main thread. At its tenth call it asks whether the console is
docked and hands the answer to 0x3366420, which calls `display_use_second`; `performance_mode_size` is the argument.

A worker draws and shows the picture. After `swapchain_present`, `window_take_picture` (0x3e6f7c) compares +0x278 with +0x279, makes the
window anew when they differ, and takes the next picture from it.

`drawing_queue` (0x3c93a8) queues a function for that worker, which runs them one by one in their order; `drawing_wait` (0x3cb948) waits for
one. The main thread uses the two together where it needs something of the drawing, as in `OnColorPicked` (0x2e3a94).

**The showing comes a turn late.** At the end of a turn the main loop only notes that the picture is to be shown (0x308f90). The next turn sends that note
in its middle (0x283cd8): `draw_commands_open`, `draw_commands_pending`, `draw_commands_send`, `draw_commands_close`. At the start of a turn the picture of
the turn before is therefore drawn but not shown.

`performance_mode_ran` runs in the middle of a turn, so when the console is docked or undocked two pictures drawn in the old size are shown in the
new window.

## The scene's part

`performance_mode_size`'s function has scenes drawn at five sixths of the picture's width and height, on a television (0x3366454) and in the hand (0x33664b4), through
`scene_scale_set` (0xaee828): a float, whether it is not 1, and that it changed, after which the render targets are made anew.

## Graphics memory

The engine takes graphics memory from heaps of fixed limits (`graphics_heap_table`). A heap grows by a tenth of its limit at a time.

| kind | most | what |
|---|---|---|
| 2 | 768 MB | textures |
| 3 | 256 MB | |
| 1 | 15 MB | |
| 4 | 30 MB | |
| 5 | 300 MB | render targets, compressible |

A second table before it (nine entries of 0x30 bytes) is for small blocks of kinds 1 to 3. Without room `texture_create` returns null, and
its callers do not look: with pictures of 3840x2160 kind 5 is full while a battle loads, and the light probe's null texture ends the
game at 0x3c2f64.

## From the scene to the picture

A frame's last passes, the same in both games of the engine:

1. Tone mapping into an sRGB target of the scene's size, with the brightness in alpha.
2. FXAA into a plain RGBA8 target of the scene's size. There is no temporal anti-aliasing in a frame, no motion vectors and no jitter of the camera, though the program names
   targets for them.
3. A compute pass mixes a table of 32x32x32 graded colors.
4. One triangle draws the scene into the window's picture through that table, stretched with a linear filter.
5. The interface is drawn on top at the picture's own size.
