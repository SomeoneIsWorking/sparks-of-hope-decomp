# The size of the pictures

At start-up `main` builds the engine's display with one 64-bit value: the width in the low half, the height in the high half
(`display_size_width`, `display_size_height`). It is 1920x1080; a switch named `720p` on the program's command line makes it 1280x720.
The program never asks the console for the resolution of the display, only whether it is docked (`nn::oe::GetOperationMode`).
