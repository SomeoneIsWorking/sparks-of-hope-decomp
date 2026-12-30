# How the interface is laid out

Each part of the interface is a graph (`.muigraph`, listed by `tools/script.py`). Its `UI:Root` draws a tree of widgets.

## The graphs' own scale

A graph is made for a picture of 1920x1080. Its topmost widget has that size and is scaled by the output of `UI:Screen Size` divided by
1920x1080, so it fits any picture.

Parts that belong to a place in the world (speech bubbles, hit signs, damage previews, health bars, markers at the edge) differ. Their topmost widget is
1920x1080 without a scale, in the middle of the picture, and mostly cuts what is outside of it. The widget below has the place, in the picture's own
pixels from its middle, and the scale. In a picture larger than 1920x1080 all outside the middle 1920x1080 is therefore cut.

## The widgets in memory

`ui_root_run` (x0 = the node, x1 = its pins) runs the graph; each `UI:LayoutWidget` (`ui_layout_widget_run`) adds itself to an array, a parent
before what is below it. Then the array is laid out for the size of the view, at `ui_root_lay_out` (x21 = the array, x2 = the view's width and height).

A widget has 0x88 bytes. In brackets the pins of the node.

| offset | what |
|---|---|
| +0x00, +0x08 | the place in the parent it hangs on, 0 to 1 (2), across and down |
| +0x04, +0x0C | its distance from there (1) |
| +0x10, +0x18 | its own point that hangs there, 0 to 1 (6) |
| +0x20, +0x28 | its size as a part of the parent's (4) |
| +0x24, +0x2C | its size (3), added to that |
| +0x30, +0x34 | its least size |
| +0x38, +0x3C | its largest size, 4096 without one |
| +0x40, +0x41 | whether it is as wide, as high, as what it contains |
| +0x42 | whether it cuts what is outside of it (12) |
| +0x48, +0x4C | its scale (7) |
| +0x50 | its order (11) |
| +0x78 | the layout of what is below it, such as a row (`Moria::Services::UILayout::Stack`); 0 for the usual one |
| +0x80 | how many widgets are below it, at all depths |

## Sizes that follow the content

`ui_canvas_content` measures what a widget contains in pixels of the picture, and the widget is then scaled like all others. So where something above it is scaled,
the scale counts twice: in a picture of 3840x2160 the widget is twice as large as it should be, and what hangs on its middle or far edge is
moved. The least and the largest size are divided by the scale instead, so they count in pixels of the picture. At 1920x1080 the graphs' own scale is 1 and neither shows.
Examples: the ribbon with the game's name in the main menu, "Here we go" before a battle.

A row measures and places its content without any scale and is right at every size.

## Loading the graphs

`ui_system_create` (0x2c33ccc) makes the UI system early in the start. It hands the graphs to the long-task workers and only then calls `ui_root_register`, which registers the node type `UI:Root`.
A worker that comes to a graph's root before that gets null from `node_type_create_node` and reads address 0 at 0xe7878. On the console the register call is a few dozen instructions away.
