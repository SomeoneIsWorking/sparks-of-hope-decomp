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

A worker draws and shows the picture. After `swapchain_present`, 0x3e6f7c compares +0x278 with +0x279, makes the window anew when they
differ, and takes the next picture from it. The main thread's turn and the worker's drawing overlap, so a size changed in
`performance_mode_ran` can meet a picture that was prepared in the old size.

The main loop waits for a task with 0x3cb948 (x0 = the task, x1 = the wait's name); `WaitForDrawCallbacks` at 0x308e90 is one such wait.
0x3c93a8 queues a function for the drawing (x0 = the function, w1 = flags, x8 = where the task goes).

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
