# The size of the pictures

At start-up `main` builds the engine's display with one 64-bit value: the width in the low half, the height in the high half
(`display_size_width`, `display_size_height`). It is 1920x1080; a switch named `720p` on the program's command line makes it 1280x720.
The program never asks the console for the resolution of the display, only whether it is docked (`nn::oe::GetOperationMode`).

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
